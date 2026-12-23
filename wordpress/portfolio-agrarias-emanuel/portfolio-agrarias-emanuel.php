<?php
/**
 * Plugin Name: Portfólio Agrárias - Emanuel Santana
 * Description: Cria a página /emanuel-santana/ com o portfólio e o currículo. Não altera tema nem outras páginas. Para tirar do ar, desative o plugin.
 * Version: 1.0.0
 * Requires PHP: 7.4
 * Author: Emanuel Santana
 */
if (!defined('ABSPATH')) { exit; }

const PAE_SLUG = 'emanuel-santana';
const PAE_OPCAO = 'pae_pagina_id';

function pae_dados() {
    $j = json_decode((string) file_get_contents(__DIR__ . '/site/dados/curriculo.json'), true);
    return is_array($j) ? $j : array();
}

/** Texto simples guardado no WordPress, para busca interna e leitura sem o modelo visual. */
function pae_conteudo() {
    $c = pae_dados();
    $h = '<p>' . esc_html($c['intro'] ?? '') . ' ' . esc_html($c['situacao'] ?? '') . '</p><h2>Projetos</h2><ul>';
    foreach (($c['projetos'] ?? array()) as $p) { $h .= '<li><strong>' . esc_html($p['nome']) . ':</strong> ' . esc_html($p['texto']) . '</li>'; }
    $h .= '</ul><h2>TCC</h2><p><a href="' . esc_url($c['tcc']['riunir'] ?? '') . '">TCC no repositório da UNIR</a></p>';
    return $h;
}

register_activation_hook(__FILE__, function () {
    $id = (int) get_option(PAE_OPCAO);
    if ($id && get_post_status($id)) { wp_update_post(array('ID' => $id, 'post_status' => 'publish')); return; }
    if (get_page_by_path(PAE_SLUG)) { wp_die('Já existe uma página /' . PAE_SLUG . '/. Nada foi alterado.'); }
    $c = pae_dados();
    $id = wp_insert_post(array(
        'post_type' => 'page', 'post_status' => 'publish', 'post_name' => PAE_SLUG,
        'post_title' => 'Emanuel Santana: satélite, mapas e floresta em Rondônia',
        'post_excerpt' => $c['intro'] ?? '', 'post_content' => pae_conteudo(),
        'comment_status' => 'closed', 'ping_status' => 'closed',
    ), true);
    if (!is_wp_error($id)) { update_option(PAE_OPCAO, $id, false); }
});

register_deactivation_hook(__FILE__, function () {
    $id = (int) get_option(PAE_OPCAO);
    if ($id && get_post_status($id)) { wp_update_post(array('ID' => $id, 'post_status' => 'draft')); }
});

add_filter('template_include', function ($modelo) {
    $id = (int) get_option(PAE_OPCAO);
    if (!$id || !is_page($id) || post_password_required($id)) { return $modelo; }
    if (!defined('LITESPEED_NO_OPTM')) { define('LITESPEED_NO_OPTM', true); }
    return __DIR__ . '/modelo.php';
}, 99);
