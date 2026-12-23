<?php
if (!defined('ABSPATH')) { exit; }
$pae_base = esc_url(plugins_url('site/', __FILE__));
$pae_html = (string) file_get_contents(__DIR__ . '/site/index.html');
$pae_v = (string) filemtime(__DIR__ . '/site/index.html');
$pae_html = preg_replace('/\b(src|href)="((?:img|fontes|dados)\/[^"]+)"/', '$1="' . $pae_base . '$2?v=' . $pae_v . '"', $pae_html);
$pae_html = str_replace(
    array('href="estilo.css"', 'src="app.js"', 'href="Curriculo_Emanuel_Santana.pdf"'),
    array('href="' . $pae_base . 'estilo.css?v=' . $pae_v . '"', 'src="' . $pae_base . 'app.js?v=' . $pae_v . '"', 'href="' . $pae_base . 'Curriculo_Emanuel_Santana.pdf?v=' . $pae_v . '"'),
    $pae_html
);
echo $pae_html; // phpcs:ignore -- HTML próprio do plugin, sem entrada de usuário.
