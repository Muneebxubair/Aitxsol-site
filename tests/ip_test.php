<?php
// Unit tests for ipcheck.php. Run: php tests/ip_test.php
require __DIR__ . '/../ipcheck.php';
$fail = 0;
function t(string $name, $got, $want): void { global $fail; if ($got === $want) echo "PASS  $name\n"; else { echo "FAIL  $name (got " . var_export($got, true) . ", want " . var_export($want, true) . ")\n"; $fail = 1; } }
t('plain visitor: socket address',               aitx_client_ip(['REMOTE_ADDR' => '203.0.113.9']), '203.0.113.9');
t('spoofed header from a normal visitor ignored', aitx_client_ip(['REMOTE_ADDR' => '203.0.113.9', 'HTTP_CF_CONNECTING_IP' => '1.2.3.4']), '203.0.113.9');
t('header believed when sender is Cloudflare v4', aitx_client_ip(['REMOTE_ADDR' => '104.16.1.1', 'HTTP_CF_CONNECTING_IP' => '198.51.100.7']), '198.51.100.7');
t('header believed when sender is Cloudflare v6', aitx_client_ip(['REMOTE_ADDR' => '2a06:98c0:3600::103', 'HTTP_CF_CONNECTING_IP' => '198.51.100.7']), '198.51.100.7');
t('v4-mapped Cloudflare address recognised',       aitx_client_ip(['REMOTE_ADDR' => '::ffff:104.16.1.1', 'HTTP_CF_CONNECTING_IP' => '198.51.100.7']), '198.51.100.7');
t('garbage header from Cloudflare ignored',        aitx_client_ip(['REMOTE_ADDR' => '104.16.1.1', 'HTTP_CF_CONNECTING_IP' => 'not-an-ip']), '104.16.1.1');
t('just outside a Cloudflare range not trusted',   aitx_client_ip(['REMOTE_ADDR' => '104.15.255.255', 'HTTP_CF_CONNECTING_IP' => '198.51.100.7']), '104.15.255.255');
t('last address inside a range trusted',           aitx_client_ip(['REMOTE_ADDR' => '104.23.255.255', 'HTTP_CF_CONNECTING_IP' => '198.51.100.7']), '198.51.100.7');
t('X-Forwarded-For never used',                    aitx_client_ip(['REMOTE_ADDR' => '203.0.113.9', 'HTTP_X_FORWARDED_FOR' => '9.9.9.9']), '203.0.113.9');
t('no address at all',                             aitx_client_ip([]), 'unknown');
exit($fail);
