<?php
/**
 * Plugin Name: Portfólio Agrárias - Emanuel Santana
 * Description: Portfólio em /portfolios/engenheiroflorestalemanueljosenerisantana/, com o cabeçalho e o rodapé do site. Não altera tema nem outras páginas. Para tirar do ar, desative o plugin.
 * Version: 2.0.3
 * Requires PHP: 7.4
 * Author: Emanuel Santana
 */
if (!defined('ABSPATH')) { exit; }

const PAE_VERSAO = '2.0.3';
const PAE_SLUG = 'engenheiroflorestalemanueljosenerisantana';
const PAE_ANTIGO = 'emanuel-santana';
const PAE_TITULO = 'Emanuel Santana: engenharia florestal com satélite, mapas e dados';
const PAE_OPCAO = 'pae_pagina_id';

function pae_dados() {
    $j = json_decode((string) file_get_contents(__DIR__ . '/site/dados/curriculo.json'), true);
    return is_array($j) ? $j : array();
}

function pae_pai() { $p = get_page_by_path('portfolios'); return $p ? (int) $p->ID : 0; }
function pae_e_a_pagina() { $id = (int) get_option(PAE_OPCAO); return $id && is_page($id); }

/** Texto simples guardado no WordPress, para busca interna e leitura sem o modelo visual. */
function pae_conteudo() {
    $c = pae_dados();
    $h = '<p>' . esc_html($c['intro'] ?? '') . ' ' . esc_html($c['situacao'] ?? '') . '</p><h2>Projetos</h2><ul>';
    foreach (($c['projetos'] ?? array()) as $p) { $h .= '<li><strong>' . esc_html($p['nome']) . ':</strong> ' . esc_html($p['fiz'] . ' ' . $p['resultado']) . '</li>'; }
    $h .= '</ul><h2>Pesquisa</h2><p><a href="' . esc_url($c['tcc']['riunir'] ?? '') . '">Pesquisa no repositório da UNIR</a></p>';
    return $h;
}

register_activation_hook(__FILE__, function () {
    $id = (int) get_option(PAE_OPCAO);
    if ($id && get_post_status($id)) { wp_update_post(array('ID' => $id, 'post_status' => 'publish')); return; }
    if (get_page_by_path('portfolios/' . PAE_SLUG)) { wp_die('Já existe uma página /' . PAE_SLUG . '/. Nada foi alterado.'); }
    $c = pae_dados();
    $id = wp_insert_post(array(
        'post_type' => 'page', 'post_status' => 'publish', 'post_name' => PAE_SLUG,
        'post_title' => PAE_TITULO,
        'post_excerpt' => $c['intro'] ?? '', 'post_content' => pae_conteudo(),
        'post_parent' => pae_pai(), 'comment_status' => 'closed', 'ping_status' => 'closed',
    ), true);
    if (!is_wp_error($id)) { update_option(PAE_OPCAO, $id, false); }
});

register_deactivation_hook(__FILE__, function () {
    $id = (int) get_option(PAE_OPCAO);
    if ($id && get_post_status($id)) { wp_update_post(array('ID' => $id, 'post_status' => 'draft')); }
});

/** Muda o endereço uma única vez por versão e limpa só o cache desta página. */
add_action('init', function () {
    $id = (int) get_option(PAE_OPCAO);
    if (!$id || get_option('pae_versao') === PAE_VERSAO || !get_post_status($id)) { return; }
    update_option('pae_versao', PAE_VERSAO, false);
    $c = pae_dados();
    $antigo = get_permalink($id);
    wp_update_post(array(
        'ID' => $id, 'post_name' => PAE_SLUG, 'post_parent' => pae_pai(), 'post_title' => PAE_TITULO,
        'post_excerpt' => $c['intro'] ?? '', 'post_content' => pae_conteudo(),
    ));
    do_action('litespeed_purge_post', $id);
    do_action('litespeed_purge_url', $antigo);
    // segunda limpeza: uma visita durante a troca pode guardar de novo a cópia antiga
    wp_schedule_single_event(time() + 60, 'pae_limpar_cache', array($id));
}, 20);
add_action('pae_limpar_cache', function ($id) { do_action('litespeed_purge_post', (int) $id); });

/** O endereço antigo leva ao novo. */
add_action('template_redirect', function () {
    $r = trim((string) wp_parse_url(wp_unslash($_SERVER['REQUEST_URI'] ?? ''), PHP_URL_PATH), '/');
    $id = (int) get_option(PAE_OPCAO);
    if (PAE_ANTIGO === $r && $id && 'publish' === get_post_status($id)) { wp_safe_redirect(get_permalink($id), 301); exit; }
}, 1);

/** Título e descrição próprios, sem repetir os do plugin de SEO. */
add_filter('aioseo_disable', function ($v) { return pae_e_a_pagina() ? true : $v; });
add_filter('pre_get_document_title', function ($t) { return pae_e_a_pagina() ? PAE_TITULO : $t; }, 99);
add_action('wp', function () { if (pae_e_a_pagina()) { remove_action('wp_head', 'rel_canonical'); } });

add_filter('template_include', function ($modelo) {
    if (!pae_e_a_pagina() || post_password_required()) { return $modelo; }
    if (!defined('LITESPEED_NO_OPTM')) { define('LITESPEED_NO_OPTM', true); }
    return __DIR__ . '/modelo.php';
}, 99);
