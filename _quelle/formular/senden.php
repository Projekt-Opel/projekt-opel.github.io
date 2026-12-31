<?php
/* Empfänger für die Formulare auf projektopel.de.
   Leitet jede Nachricht als E-Mail an info@projektopel.de weiter und speichert sie nicht.
   Einrichtung: Datei auf einen Webserver mit PHP legen, ABSENDER anpassen, Adresse in _quelle/bauen.py bei FORMULAR_ZIEL eintragen. */
const EMPFAENGER = 'info@projektopel.de';
const ABSENDER   = 'formular@example.org';   // Adresse einer Domain, für die dieser Server E-Mails senden darf (SPF, DKIM)
const ERLAUBT    = ['https://projektopel.de', 'https://www.projektopel.de'];
const PRO_STUNDE = 8;                         // Nachrichten je Besucher und Stunde

function antwort(int $code, bool $ok, string $grund = ''): never {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'grund' => $grund]);
    exit;
}
function feld(string $name, int $max): string {
    $w = $_POST[$name] ?? '';
    if (!is_string($w) || !mb_check_encoding($w, 'UTF-8')) return '';
    $w = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', str_replace(["\r\n", "\r"], "\n", $w));
    return trim(mb_substr($w, 0, $max));
}
$zeile = fn(string $w): string => trim(preg_replace('/\s+/u', ' ', $w));   // keine Zeilenumbrüche in Kopfzeilen

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('Vary: Origin');
$herkunft = $_SERVER['HTTP_ORIGIN'] ?? '';
if (!in_array($herkunft, ERLAUBT, true)) antwort(403, false, 'herkunft');
header('Access-Control-Allow-Origin: ' . $herkunft);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') antwort(405, false, 'methode');

/* Fallen für automatische Einträge: verstecktes Feld ausgefüllt oder schneller als drei Sekunden */
if (feld('website', 200) !== '' || (int) feld('dauer', 12) < 3) antwort(200, true);

$name = $zeile(feld('name', 120));
$mail = $zeile(feld('email', 200));
$betreff = $zeile(feld('betreff', 150)) ?: 'Nachricht über projektopel.de';
$text = feld('text', 8000);
if (!filter_var($mail, FILTER_VALIDATE_EMAIL)) antwort(422, false, 'email');
if (mb_strlen($text) < 5) antwort(422, false, 'text');

/* Grenze je Besucher: gespeichert wird nur eine Prüfsumme mit Zähler, höchstens eine Stunde */
$datei = sys_get_temp_dir() . '/po-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('YmdH') . __FILE__);
foreach (glob(sys_get_temp_dir() . '/po-*') ?: [] as $alt) if (@filemtime($alt) < time() - 3600) @unlink($alt);
$n = (int) @file_get_contents($datei) + 1;
if ($n > PRO_STUNDE) antwort(429, false, 'grenze');
@file_put_contents($datei, (string) $n, LOCK_EX);

$kopf = [
    'From' => 'Website Projekt Opel <' . ABSENDER . '>',
    'Reply-To' => $mail,
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=utf-8',
    'Content-Transfer-Encoding' => 'base64',
    'Auto-Submitted' => 'auto-generated',
];
$inhalt = $text . "\n\n-- \nGesendet über das Formular auf projektopel.de\nName: " . ($name ?: 'nicht angegeben') . "\nE-Mail: " . $mail . "\n";
$ok = mail(EMPFAENGER, mb_encode_mimeheader($betreff, 'UTF-8', 'B', "\r\n"), chunk_split(base64_encode($inhalt)), $kopf, '-f' . ABSENDER);
antwort($ok ? 200 : 502, $ok, $ok ? '' : 'versand');
