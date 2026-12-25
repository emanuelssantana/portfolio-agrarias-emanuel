# Tartaruga-da-amazonia (Podocnemis expansa) procedural, Blender 5.3, sem janela.
# blender -b -P tartaruga.py -- <saida> [quadros: "0,8" ou "todos"] [largura] [amostras] [salvar]
# Medidas tiradas das fotos J81A0312, 0314, 0319, 0321, 0323, 0331 e 0345 de Emanuel Santana.
# Cabeca para -X (esquerda da imagem), camera do lado -Y, Z para cima. Casco com 2 unidades.
import bpy, sys, os, math
import numpy as np
from mathutils import Vector, kdtree

A = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT = os.path.abspath(A[0]) if A else os.getcwd()
QUAIS = A[1] if len(A) > 1 else '0'
LARG = int(A[2]) if len(A) > 2 else 960
AMOS = int(A[3]) if len(A) > 3 else 48
SALVA = len(A) > 4 and A[4] == 'salvar'
AQUI = os.path.dirname(os.path.abspath(__file__))
NF = 32                      # quadros do laco
CHAO = -0.345
rng = np.random.default_rng(7)

# ---------- utilidades
def lin(c):
    c = np.asarray(c, float)/255
    return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def ss(a, b, x):
    t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def mix(a, b, t):
    t = np.asarray(t)[..., None]; return a*(1-t)+b*t
_L = rng.random((64, 64, 64))
_G = np.linalg.qr(np.random.default_rng(4).normal(size=(3, 3)))[0]
def ruido(p):               # ruido de valor 3D, 0..1
    p = np.asarray(p, float) @ _G; i = np.floor(p).astype(int); f = p-i; f = f*f*(3-2*f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                w = (f[..., 0] if a else 1-f[..., 0])*(f[..., 1] if b else 1-f[..., 1])*(f[..., 2] if c else 1-f[..., 2])
                r = r+w*_L[(i[..., 0]+a) % 64, (i[..., 1]+b) % 64, (i[..., 2]+c) % 64]
    return r
def fbm(p, o=4):
    s = 0; a = .5; t = 0
    for k in range(o):
        s = s+a*ruido(np.asarray(p)*2**k+17.3*k); t += a; a *= .5
    return s/t
_VP = rng.random((64, 64, 2))
def celulas(x, y, per=None):   # Worley 2D: distancia F2-F1 (sulco entre placas); y pode ser periodico
    ix = np.floor(x).astype(int); iy = np.floor(y).astype(int); f1 = np.full(x.shape, 9.); f2 = f1.copy()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cy = iy+b; ky = cy % per if per else cy
            q = _VP[(ix+a) % 64, ky % 64]
            d = np.hypot(ix+a+.15+.7*q[..., 0]-x, cy+.15+.7*q[..., 1]-y)
            m = d < f1; f2 = np.where(m, f1, np.minimum(f2, d)); f1 = np.where(m, d, f1)
    return f2-f1
def grade(nu, nv, fecha=True):
    m = nv if fecha else nv-1
    i, j = np.meshgrid(np.arange(nu-1), np.arange(m), indexing='ij'); k = (j+1) % nv
    return np.stack([i*nv+j, i*nv+k, (i+1)*nv+k, (i+1)*nv+j], -1).reshape(-1, 4)
def normais(P, fecha=True):
    du = np.gradient(P, axis=0)
    dv = (np.roll(P, -1, 1)-np.roll(P, 1, 1)) if fecha else np.gradient(P, axis=1)
    n = np.cross(dv, du); return n/np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
def malha(nome, V, F, cor, mat):
    me = bpy.data.meshes.new(nome); V = np.round(V.reshape(-1, 3)*32768)/32768; cor = np.round(cor*2048)/2048
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype('f').ravel())
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype('i').ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype='i'))
    me.update(calc_edges=True)
    c = me.color_attributes.new('cor', 'FLOAT_COLOR', 'POINT')
    c.data.foreach_set('color', np.c_[cor.reshape(-1, 3), np.ones(len(V))].astype('f').ravel())
    me.shade_smooth(); o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
    me.materials.append(mat); return o

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def material(nome, rug, bump, escala, sss=0, espec=.4, coat=0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF']
    a = n.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'cor'
    n.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = espec
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .3
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.03, .012, .008)
        b.inputs['Subsurface Scale'].default_value = .5
    if bump:   # so no casco (parado); nas patas a textura escorregaria
        t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = escala; t.inputs['Detail'].default_value = 6
        co = n.nodes.new('ShaderNodeTexCoord'); n.links.new(co.outputs['Object'], t.inputs['Vector'])
        u = n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .01
        n.links.new(t.outputs['Fac'], u.inputs['Height']); n.links.new(u.outputs['Normal'], b.inputs['Normal'])
    return m
M_CASCO = material('casco', .5, .35, 45, espec=.42)
M_PELE = material('pele', .62, 0, 0, sss=.08, espec=.32)
M_UNHA = material('unha', .3, 0, 0, espec=.5)
M_OLHO = material('olho', .06, 0, 0, espec=.8, coat=1)

# ---------- CASCO
H = .445; APX = -.06
def borda(phi):              # phi 0 = frente, pi = cauda, sinal = lado
    c = np.cos(phi); s = np.sin(phi); x = -c
    y = .735*np.sign(s)*np.abs(s)**.93*(1+.10*x-.03*x*x)
    r = 1+.035*ss(.55, 1, x)
    z = .125*np.abs(np.clip(-x, 0, 1))**2.6+.13*np.clip(x, 0, 1)**2.4
    # recortes suaves entre os marginais de tras
    r = r-.010*ss(.1, .8, x)*np.abs(np.cos(phi*12))**12
    return np.stack([x*r, y*r, z], -1)
def casco(phi, t):           # t 0 = topo, 1 = borda
    B = borda(phi); x = -np.cos(phi)
    fr = np.clip(-x, 0, 1); tr = np.clip(x, 0, 1)
    a = 2.25-.15*fr-.40*tr; b = .62+.05*fr+.36*tr**1.5
    h = (1-np.clip(t, 0, 1)**a)**b
    h = h-.045*tr**1.5*np.exp(-((t-.82)/.13)**2)      # aba mais aberta atras
    X = APX*(1-t)+B[..., 0]*t; Y = B[..., 1]*t
    Z = H*h+B[..., 2]*(1-h)
    Z = Z+.006*np.exp(-(Y/.05)**2)*ss(.95, .5, t)
    return np.stack([X, Y, Z], -1)
def plano(X, Y):             # ponto do disco unitario -> superficie
    X = np.asarray(X, float); Y = np.asarray(Y, float)
    return casco(np.arctan2(Y, -X), np.hypot(X, Y))

def anel(phi):               # onde acabam os costais e comecam os marginais
    x = -np.cos(phi); return .80+.10*np.sin(phi)**2-.02*np.clip(x, 0, 1)
def suturas():
    L = []
    def seg(P, n=160, w=.006):
        P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        u = np.linspace(0, d[-1], n); x = np.interp(u, d, P[:, 0]); y = np.interp(u, d, P[:, 1])
        k = np.ones(9)/9; f = lambda v: np.convolve(np.r_[[v[0]]*4, v, [v[-1]]*4], k, 'valid')
        x = f(x); y = f(y); s = rng.random()*50; e = np.sin(np.pi*np.linspace(0, 1, n))**.4
        x += e*w*2*(fbm(np.stack([u*9+s, u*0, u*0], -1))-.5)*2; y += e*w*2*(fbm(np.stack([u*9+s, u*0+9, u*0], -1))-.5)*2
        L.append(plano(x, y))
    ph = np.linspace(-np.pi, np.pi, 1800); r = anel(ph)+.006*np.cos(ph*12)+.012*(fbm(np.stack([np.cos(ph)*5, np.sin(ph)*5, ph*0], -1))-.5)
    L.append(casco(ph, r))
    vx = [-.45, -.13, .20, .50]                       # suturas entre vertebrais
    em = [(-.60, .27), (-.45, .185), (-.29, .275), (-.13, .195), (.035, .265), (.20, .175), (.35, .235), (.50, .115)]
    for x in vx: seg([(x-.012, -.19), (x+.01, 0), (x-.012, .19)], 90)
    for s in (1, -1):
        q = lambda p: (p[0], s*p[1])
        a0 = np.deg2rad(24); r0 = anel(a0)
        seg([(-r0*np.cos(a0), s*r0*np.sin(a0)), q(em[0])]+[q(p) for p in em[1:]], 420, .004)
        a5 = np.deg2rad(180-19); r5 = anel(a5); seg([q(em[7]), (-r5*np.cos(a5), s*r5*np.sin(a5))], 90)
        for (p, g) in ((em[2], 74), (em[4], 101), (em[6], 128)):   # entre costais
            a = np.deg2rad(g); rr = anel(a); f = (-rr*np.cos(a), rr*np.sin(a))
            m = (.55*p[0]+.45*f[0]+.015, .5*(p[1]+f[1])); seg([q(p), q(m), q(f)], 220)
        g = np.array([15, 30, 45, 59, 73.5, 88, 102, 116, 130, 145, 162])   # marginais: 12 por lado
        for d in np.deg2rad(g):
            t = np.linspace(anel(d), 1, 60); L.append(casco(s*(d+.02*np.sin((t-t[0])*9)), t))
    for d in (0, np.pi): L.append(casco(np.full(60, d), np.linspace(anel(d), 1, 60)))
    return np.concatenate(L)

def logo_mapa():
    im = bpy.data.images.load(os.path.join(AQUI, 'logo-casco.png')); w, h = im.size
    a = np.empty(w*h*4, 'f'); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)
    bpy.data.images.remove(im); return a[..., 3]
def amostra(I, u, v):
    h, w = I.shape; ok = (u > 0) & (u < 1) & (v > 0) & (v < 1)
    x = np.clip(u*(w-1), 0, w-2); y = np.clip(v*(h-1), 0, h-2); i = x.astype(int); j = y.astype(int); a = x-i; b = y-j
    return ok*((I[j, i]*(1-a)+I[j, i+1]*a)*(1-b)+(I[j+1, i]*(1-a)+I[j+1, i+1]*a)*b)

def faz_casco():
    NP, NT = 1500, 460
    phi = np.linspace(-np.pi, np.pi, NP, endpoint=False); t = 1-(1-np.linspace(0, 1, NT))**1.35; t[0] = .0008
    T, PH = np.meshgrid(t, phi, indexing='ij'); P = casco(PH, T); N = -normais(P)
    if N[NT//3, 0, 2] < 0: N = -N
    S = suturas(); kd = kdtree.KDTree(len(S))
    for i, p in enumerate(S): kd.insert(p, i)
    kd.balance(); d = np.array([kd.find(p)[2] for p in P.reshape(-1, 3)]).reshape(T.shape)
    n1 = fbm(P*3, 4); n2 = fbm(P*np.array([14, 14, 14]), 4); n3 = fbm(P*60, 3); n4 = fbm(P*45+5, 3)
    n5 = ruido(P*150); n6 = ruido(P*95+31)
    marg = ss(-.012, .012, T-anel(PH))
    linha = np.exp(-(d/.0044)**2); larga = np.exp(-(d/.030)**2)
    # relevo: placas levemente almofadadas, sulco fino, estrias de crescimento discretas
    dz = -.0060*linha+.006*ss(0, .09, d)+.0016*(n2-.5)+.00022*np.sin(d*210+n1*9)*ss(.015, .05, d)*ss(.16, .05, d)
    # cor
    c = mix(lin((82, 93, 97)), lin((106, 116, 117)), ss(.3, .72, n1))
    c = mix(c, lin((76, 80, 78)), .55*ss(.48, .75, n2))
    c = mix(c, lin((164, 166, 156)), .36*ss(.55, .85, n6)*ss(.35, .60, n2)*(.6+.4*marg)); c = mix(c, lin((52, 58, 60)), .50*ss(.62, .85, n5))
    c = mix(c, lin((150, 154, 146)), .30*ss(.56, .74, n4)*(.25+.75*marg))      # riscado claro, maior nos marginais
    c = mix(c, lin((92, 78, 64)), .45*ss(.62, .75, n3)*(.4+.6*marg))           # pontinhos pardos
    c = mix(c, lin((128, 136, 132)), .30*larga)
    c = mix(c, lin((178, 180, 168)), .70*linha*(.65+.35*ss(.3, .6, n2)))
    c = mix(c, lin((176, 160, 128)), .5*ss(.9985, 1, T))                   # fio claro da borda
    # logo: lado visivel, na propria textura; some nas ranhuras
    k = int(NT*.5); Yv = np.linalg.norm(np.diff(P, axis=0, prepend=P[:1]), axis=-1).cumsum(0)
    ib = np.argmin(np.abs(phi+np.pi/2)); arco = Yv[np.argmin(np.abs(t-anel(-np.pi/2))), ib]
    larg = .74; alt = larg/LOGO_R; cx = -.13
    v = (arco-.050-Yv+.17*(P[..., 0]-cx))/alt; u = (P[..., 0]-cx)/larg+.5
    lg = amostra(LOGO, u, v)*(P[..., 1] < 0)*(1-np.clip(1.25*np.exp(-(d/.011)**2), 0, 1))
    c = mix(c, lin((214, 222, 214)), .40*lg*(.55+.45*ss(.35, .6, n4))*(1-.5*ss(.6, .85, n5))); dz = dz+.0012*lg
    P = P+N*dz[..., None]
    # espessura e avesso da borda
    B = P[-1]; R = B-np.array([0, 0, 0]); avesso = [B]; ac = [c[-1]]
    for f, dzz, cor in ((.995, -.012, (120, 104, 82)), (.975, -.020, (92, 74, 56)), (.90, -.012, (70, 54, 42)), (.80, .02, (52, 40, 32))):
        q = B*np.array([f, f, 1])+np.array([0, 0, dzz]); avesso.append(q); ac.append(np.broadcast_to(lin(cor), q.shape))
    P = np.concatenate([P, np.array(avesso[1:])]); c = np.concatenate([c, np.array(ac[1:])])
    return malha('casco', P, grade(P.shape[0], NP), c, M_CASCO)

LOGO = logo_mapa(); LOGO_R = LOGO.shape[1]/LOGO.shape[0]
corpo = bpy.data.objects.new('corpo', None); sc.collection.objects.link(corpo)
faz_casco().parent = corpo

# ---------- PLASTRAO com ponte lateral
def faz_plastrao():
    nv, nu = 500, 90; ph = np.linspace(-np.pi, np.pi, nv, endpoint=False); B = borda(ph); x = -np.cos(ph)
    ponte = ss(.50, .28, np.abs(x+.05))
    f = .74+.20*ponte; zb = np.where(True, -.13+.145*ponte, 0)
    E = np.stack([B[:, 0]*(.80+.03*ponte), B[:, 1]*f, zb], -1)
    r = np.linspace(1, 0.001, nu)[:, None]
    X = E[None, :, 0]*r; Y = E[None, :, 1]*r; fundo = -.285+.02*np.abs(X)**2
    k = (1-r**3.2)**.55; Z = E[None, :, 2]*(1-k)+fundo*k
    P = np.stack([X, Y, Z], -1); n = fbm(P*7, 4); m = fbm(P*np.array([22, 9, 22])+3, 3)
    c = mix(lin((192, 164, 116)), lin((128, 96, 66)), ss(.4, .7, n))
    esc = np.clip(ss(.40, .56, m)*.6+1.*ss(.55, .85, r)*(.45+.55*ponte[None]), 0, 1)
    c = mix(c, lin((52, 36, 26)), .92*esc)
    malha('plastrao', P, grade(nu, nv), c, M_CASCO).parent = corpo
faz_plastrao()

# ---------- PELE
CINZA, PARDO, TAN, ROSA = lin((104, 102, 94)), lin((116, 104, 88)), lin((150, 128, 104)), lin((160, 124, 102))
def tubo(C, Bx, Nz, w, hu, hd, n, nv):      # secoes superelipticas ao longo de C
    a = np.linspace(0, 2*np.pi, nv, endpoint=False)[None]; e = 2/np.asarray(n)[:, None]
    cs = np.sign(np.cos(a))*np.abs(np.cos(a))**e; sn = np.sign(np.sin(a))*np.abs(np.sin(a))**e
    h = np.where(sn > 0, hu[:, None], hd[:, None])
    return C[:, None]+Bx[:, None]*(w[:, None]*cs)[..., None]+Nz[:, None]*(h*sn)[..., None]
def rugas(P, u, v, amp, fu, fv):            # u ao longo, v em volta (0..1, periodico)
    p = np.stack([u*fu, np.cos(2*np.pi*v)*fv, np.sin(2*np.pi*v)*fv], -1)
    r = np.abs(fbm(p, 3)*2-1); return -amp*(1-ss(0, .28, r))

def faz_saco():                              # pele frouxa nas aberturas, vista na 0312
    nu, nv = 200, 260; s = np.linspace(0, 1, nu); x = -.80+1.72*s
    L = np.interp(s, [0, .06, .2, .5, .8, .93, 1], [.10, .34, .52, .55, .56, .40, .06]); zc = np.interp(s, [0, .5, .85, 1], [.02, -.04, -.03, .06])
    C = np.stack([x, 0*x, zc], -1); o = np.ones(nu)
    P = tubo(C, np.tile([0, 1., 0], (nu, 1)), np.tile([0, 0, 1.], (nu, 1)), L, .10*o*np.minimum(1, L/.3), .20*o*np.minimum(1, L/.32), 2.3*o, nv)
    U, V = np.meshgrid(s, np.linspace(0, 1, nv, endpoint=False), indexing='ij')
    dd = rugas(P, U, V, .007, 42, 5); P = P+normais(P)*(-dd)[..., None]*-1
    n = fbm(P*8, 4); c = mix(TAN, ROSA, ss(.3, .7, n)*.6); c = mix(c, PARDO*.55, .6*(-dd/.009))
    malha('pele_corpo', P, grade(nu, nv), c, M_PELE).parent = corpo
    # cauda curta
    s = np.linspace(0, 1, 60); C = np.stack([.80+.28*s, 0*s, .0-.03*s-.07*s*s], -1); r = .075*(1-s)**.6+.004
    P = tubo(C, np.tile([0, 1., 0], (60, 1)), np.tile([0, 0, 1.], (60, 1)), r, r*.8, r*.8, 2*np.ones(60), 80)
    malha('cauda', P, grade(60, 80), mix(TAN, PARDO, fbm(P*20)), M_PELE).parent = corpo
faz_saco()

def rot(eixo, a):
    x, y, z = eixo; c, s = math.cos(a), math.sin(a); k = 1-c
    return np.array([[c+x*x*k, x*y*k-z*s, x*z*k+y*s], [y*x*k+z*s, c+y*y*k, y*z*k-x*s], [z*x*k-y*s, z*y*k+x*s, c+z*z*k]])
def corpo_pose(p):                           # balanco: sobe duas vezes por ciclo, rola e guina uma
    w = 2*np.pi*p
    R = rot((0, 0, 1), .022*math.sin(w+.5)) @ rot((1, 0, 0), .026*math.sin(w+.2)) @ rot((0, 1, 0), .012*math.sin(2*w+.6)-.030)
    return R, np.array([.010*math.sin(2*w+1.2), .010*math.sin(w), .010*math.cos(2*w+.4)])

# ---------- PESCOCO E CABECA (uma malha so)
NUC, NVC = 400, 240
def curva(P, n):                             # Catmull-Rom centripeta simples, reamostrada por arco
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]; a, b, c, d = Q[i-1:i+3]
        o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o = np.vstack(o+[P[-1:]]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]
    u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, o[:, k]) for k in range(3)], -1)
HT = np.linspace(0, 1, 260)                  # 0 nuca, 1 focinho
CL = .385                                     # comprimento da cabeca
def perf(x, y):                              # interpolacao suave
    v = np.interp(HT, x, y); k = np.hanning(27); k /= k.sum(); return np.convolve(np.pad(v, 13, 'reflect', reflect_type='odd'), k, 'valid')
hw = perf([0, .12, .3, .45, .6, .75, .88, .96, 1], [.104, .122, .128, .116, .096, .078, .060, .042, .010])
hu = perf([0, .12, .3, .45, .6, .72, .85, .95, 1], [.088, .100, .106, .106, .102, .093, .066, .042, .009])
hd = perf([0, .12, .3, .45, .6, .75, .9, .97, 1], [.112, .122, .120, .108, .091, .073, .053, .034, .008])
_f = np.sqrt(np.clip(1-((HT-.955)/.045).clip(0, 1)**2, 1e-4, 1)); hw = hw*_f; hu = hu*_f; hd = hd*_f
HV = np.linspace(0, 1, NVC, endpoint=False)
def cabeca_local():                          # x para a frente, y lado, z cima
    C = np.stack([HT*CL, 0*HT, .010*np.sin(HT*np.pi)-.012*HT**3], -1)
    return tubo(C, np.tile([0, 1., 0], (260, 1)), np.tile([0, 0, 1.], (260, 1)), hw, hu, hd, np.interp(HT, [0, .2, .8, 1], [2, 2.45, 2.5, 2]), NVC)
OLHO_T, OLHO_Y, OLHO_Z = .73*CL, .056, .052; R_OLHO = .026
def cabeca_pinta():
    P = cabeca_local(); N = normais(P)
    if (N[100, 0]*[0, 1, 0]).sum() < 0: N = -N
    x, y, z = P[..., 0]/CL, P[..., 1], P[..., 2]; ay = np.abs(y); d = np.zeros(x.shape)
    n = fbm(P*16, 4); nf = fbm(P*55, 3); w = (n-.5)
    # olho
    eo = np.sqrt((P[..., 0]-OLHO_T)**2+(ay-OLHO_Y)**2+(z-OLHO_Z)**2)
    d += .0065*np.exp(-((eo-.031)/.012)**2)-.010*np.exp(-(eo/.017)**2)
    d += -.008*np.exp(-(y/.016)**2)*ss(.55, .68, x)*ss(.92, .8, x)*(z > 0)        # sulco entre os olhos
    # timpano: disco escuro atras da mandibula
    et = np.sqrt(((x-.23)*CL/.044)**2+((z+.030+.25*(x-.23)*CL)/.040)**2); tp = ss(1.15, .80, et+.9*w)*(ay > .05)
    d += -.006*ss(1, .6, et)*(ay > .05)+.004*np.exp(-((et-1.1)/.16)**2)*(ay > .05)
    # boca
    zb = -.022+.018*ss(.35, .55, x)-.016*ss(.86, 1, x); bo = np.exp(-((z-zb)/.0034)**2)*ss(.50, .56, x); d += -.0045*bo
    d += .004*np.exp(-((z-zb-.011)/.008)**2)*ss(.45, .6, x)                          # bico
    nar = np.exp(-(((ay-.015)/.0045)**2+((z-.012)/.0045)**2))*ss(.95, .965, x); d += -.002*nar
    # placas do alto da cabeca
    pl = np.exp(-(np.abs(x-.40-1.5*ay+.0*w)/.012)**2)*(z > .045)+np.exp(-(np.abs(x-.62+1.2*ay)/.012)**2)*(z > .05)
    d += -.0022*pl
    # cor
    cinza = mix(lin((66, 74, 78)), lin((98, 102, 98)), ss(.3, .7, n)); creme = lin((214, 194, 140)); ocre = lin((190, 164, 112))
    c = mix(cinza, lin((148, 150, 138)), .55*ss(.58, .70, nf)*(z > 0))
    ventre = ss(-.046, -.078, z+.5*w*.06); c = mix(c, mix(ROSA*1.05, creme*.8, .5*ss(.4, .65, n)), ventre)
    def mancha(cx, cz, rx, rz, forca, cor):
        nonlocal c
        e = np.sqrt(((x-cx)/rx)**2+((z-cz)/rz)**2)+2.6*w; c = mix(c, cor, forca*ss(1.2, .6, e)*(ay > .03))
    mancha(.43, .006, .075, .040, .95, creme); mancha(.40, .046, .05, .013, .6, creme)      # claras na frente do timpano
    mancha(.05, .018, .045, .040, .9, creme); mancha(.24, .046, .05, .014, .75, creme); mancha(.40, -.050, .15, .020, .95, ocre)      # atras e ao longo da mandibula
    mancha(.68, -.044, .15, .012, .6, ocre); mancha(.60, .012, .05, .010, .55, creme)
    c = mix(c, lin((34, 36, 38)), .93*tp); c = mix(c, lin((120, 112, 92)), .30*ss(.6, .2, et+.8*w)*(ay > .05))
    c = mix(c, lin((38, 36, 34)), .75*bo); c = mix(c, lin((20, 18, 18)), .8*nar); c = mix(c, lin((44, 48, 52)), .45*np.clip(pl, 0, 1))
    c = mix(c, lin((52, 54, 54)), .85*np.exp(-((eo-.026)/.005)**2))
    c = mix(c, lin((60, 60, 58)), .5*ss(.90, 1, x))
    d += .0016*(nf-.5)
    return P+N*d[..., None], c
CAB, CAB_C = cabeca_pinta()
NP_ = NUC-260
def pescoco_cabeca(p):
    w = 2*np.pi*p; R, T = corpo_pose(p)
    yaw = .20+.10*math.sin(w+1.0); pit = .17+.055*math.sin(2*w)+.03*math.sin(w)     # olha um pouco para a camera
    base = np.array([[-.52, 0, -.05], [-.76, 0, -.05], [-.95, 0, -.022]]) @ R.T+T
    nuca = np.array([-1.185+.018*math.sin(2*w+.4), -.02-.022*math.sin(w+.7), .150+.012*math.sin(2*w+1.6)+T[2]*.5])
    f = np.array([-math.cos(yaw)*math.cos(pit), -math.sin(yaw)*math.cos(pit), math.sin(pit)])
    lado = np.cross([0, 0, 1.], f); lado /= np.linalg.norm(lado); up = np.cross(f, lado)
    Mh = np.stack([f, lado, up], 1); Hd = CAB @ Mh.T+nuca
    C = curva([base[0], base[1], base[2], (base[2]+nuca)/2+[-.012, 0, -.012], nuca], NP_)
    s = np.linspace(0, 1, NP_); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]
    B = np.cross([0, 0, 1.], t); B /= np.linalg.norm(B, axis=1)[:, None]; N = np.cross(t, B)
    wd = np.interp(s, [0, .4, .75, 1], [.180, .140, .114, .106]); h1 = np.interp(s, [0, .4, .75, 1], [.100, .092, .092, .092]); h2 = np.interp(s, [0, .4, .75, 1], [.15, .130, .116, .110])
    P = tubo(C, B, N, wd, h1, h2, 2*np.ones(NP_), NVC)
    U, V = np.meshgrid(s, HV, indexing='ij'); dd = rugas(P, U, V, .0035, 8, 15)+rugas(P, U+3, V, .0030, 42, 5)*ss(.0, .3, .5-np.sin(2*np.pi*V)*.5)
    dd = dd*ss(1.0, .90, U); n = normais(P); 
    if ((P[NP_//2, 0]-C[NP_//2]) @ n[NP_//2, 0]) < 0: n = -n
    return np.concatenate([P+n*dd[..., None], Hd]), (U, V, dd), (Mh, nuca)
def cor_pescoco(U, V, dd, V0):
    z = np.sin(2*np.pi*V); n = fbm(np.stack([U*14, np.cos(2*np.pi*V)*3, z*3], -1), 4)
    c = mix(ROSA*.85, mix(lin((92, 92, 84)), lin((116, 108, 92)), n), ss(-.80, -.15, z+.7*(n-.5)))
    c = mix(c, lin((48, 42, 36)), .75*np.clip(-dd/.0075, 0, 1))
    return mix(c, np.broadcast_to(CAB_C[0], c.shape), ss(.95, 1, U))

# ---------- PATAS
def ik(S, T, l1, l2, polo):
    d = T-S; L = np.linalg.norm(d); L2 = min(L, (l1+l2)*.985); e = d/L
    a = (l1*l1-l2*l2+L2*L2)/(2*L2); h = math.sqrt(max(l1*l1-a*a, 0)); p = polo-(polo@e)*e; p /= np.linalg.norm(p)
    return S+e*a+p*h
DUTY = .66
def passo(ph, x0, y0, S, alto):              # ponto de apoio no chao e inclinacao do pe
    ph %= 1
    if ph < DUTY:
        q = ph/DUTY; x = x0-S/2+S*q; z = 0; ang = .75*ss(.68, 1, q)+.10*ss(.12, 0, q)*-1
    else:
        q = (ph-DUTY)/(1-DUTY); v = S*(1-DUTY)/DUTY                     # Hermite com a velocidade do apoio
        h = lambda a, va, b, vb: (2*q**3-3*q*q+1)*a+(q**3-2*q*q+q)*va+(-2*q**3+3*q*q)*b+(q**3-q*q)*vb
        x = h(x0+S/2, v, x0-S/2, v*.6); z = alto*math.sin(math.pi*q**.85)**1.25; ang = .75+.15*math.sin(math.pi*min(q*1.6, 1))-ss(.25, 1, q)*.85
    return x, z, float(ang)
PATAS = {
  'dian_perto': dict(f=0., S0=(-.60, -.36, -.075), x0=-.77, y0=-.66, lado=-1, tipo='d'),
  'dian_longe': dict(f=.5, S0=(-.60, .36, -.075), x0=-.77, y0=.66, lado=1, tipo='d'),
  'tras_perto': dict(f=.53, S0=(.52, -.34, -.10), x0=.66, y0=-.63, lado=-1, tipo='t'),
  'tras_longe': dict(f=.03, S0=(.52, .34, -.10), x0=.66, y0=.63, lado=1, tipo='t')}
PASSADA = .46
NUP, NVP = 260, 140
def pata(c, p):
    R, T = corpo_pose(p); S = R @ np.array(c['S0'])+T; sd = c['lado']; d = c['tipo'] == 'd'
    x, z, ang = passo(p+c['f'], c['x0'], c['y0'], PASSADA, .15 if d else .11)
    fora = .42 if d else .50; lp = .235 if d else .24; esp = .030 if d else .036
    ang *= 1 if d else .8
    horiz = np.array([-math.cos(fora), sd*math.sin(fora), 0]); K = np.array([x, c['y0'], CHAO+esp+z])
    # pivo no meio dos dedos: o punho sobe quando o pe despega
    dirm = horiz*math.cos(ang)+np.array([0, 0, -math.sin(ang)]); Wm = K-dirm*lp*.62; Pm = K+dirm*lp*.38
    if ang > 0: dedo = horiz*math.cos(ang*.35)+np.array([0, 0, -math.sin(ang*.35)]); Pm = K+dedo*lp*.38
    Wm = Wm+[0, 0, .018]
    l1, l2 = (.25, .26) if d else (.25, .24)
    polo = np.array([.60, sd*.80, .12]) if d else np.array([-.55, sd*.9, .35])
    E = ik(S, Wm, l1, l2, polo)
    C = curva([S, S*.45+E*.55+polo*.012, E, E*.5+Wm*.5, Wm, K, Pm], NUP); s = np.linspace(0, 1, NUP)
    cp = lambda q: s[np.argmin(np.linalg.norm(C-q, axis=1))]; sE, sW, sK = cp(E), cp(Wm), cp(K)
    t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]
    k0 = [0, sE, (sE+sW)/2, sW, sK, 1]
    up = np.array([0, 0, 1.]); fr = np.array([-.35, sd*1., .35]) if d else np.array([-.25, sd*1., .25])
    nm = up*math.cos(ang)+horiz*math.sin(ang)
    Nd = np.stack([np.interp(s, k0, [a[k] for a in (up, up*.5+fr*.5, fr, nm*.65+fr*.35, nm, up)]) for k in range(3)], -1)
    B = np.cross(Nd, t); B /= np.linalg.norm(B, axis=1)[:, None]; N = np.cross(t, B)
    sm = lambda v: np.convolve(np.pad(np.interp(s, k0, v), 15, 'edge'), np.hanning(31)/np.hanning(31).sum(), 'valid')
    if d: w = sm([.120, .092, .080, .068, .088, .082]); h = sm([.100, .070, .050, .040, .028, .017])
    else: w = sm([.150, .118, .096, .086, .096, .088]); h = sm([.130, .096, .076, .060, .036, .021])
    fim = np.sqrt(np.clip(1-((s-.965)/.035).clip(0, 1)**2, .0004, 1)); w = w*(.35+.65*fim); h = h*fim
    P = tubo(C, B, N, w, h, h, np.interp(s, [0, sW, 1], [2, 2.2, 2.6]), NVP); V = np.linspace(0, 1, NVP, endpoint=False)
    # coordenada fixa ao corpo da pata (nao escorrega entre quadros)
    k = np.array([0, sE, sW, sK, 1]); U = np.interp(s, k, [0, .34, .68, .87, 1])[:, None]*np.ones((1, NVP)); V = np.broadcast_to(V, U.shape)
    cs = np.cos(2*np.pi*V); sn = np.sin(2*np.pi*V); nd = 5 if d else 4
    # dedos: dobras no fim do pe
    ded = ss(.86, .99, U); vao = np.exp(-(((cs*nd/2+nd/2) % 1-1.*((cs*nd/2+nd/2) % 1 > .5))/.13)**2)*(np.abs(cs) < .97)
    C3 = C[:, None]; rec = .030*ded*vao; P = P-t[:, None]*rec[..., None]*np.where(U > .97, 1, 0)[..., None]*0
    dd = rugas(P, U, V, .0065 if not d else .005, 62, 2.0)*(1-.5*ded)+(-.004+.004*ss(0, .16, celulas(U*26, V*18, 18)))*ss(.36, .5, U)
    dd = dd-.009*ded*vao
    n = normais(P)
    if ((P[NUP//2, 0]-C[NUP//2]) @ n[NUP//2, 0]) < 0: n = -n
    P = P+n*dd[..., None]; P[..., 2] = np.maximum(P[..., 2], CHAO+.001)
    # unhas
    un = []
    a = np.linspace(-.80, .80, nd); ie = NUP-10; ta = np.array([dirm[0], dirm[1], -.10 if ang < .2 else dirm[2]*.6]); ta /= np.linalg.norm(ta)
    for q in a:
        o = C[ie]+B[ie]*w[int(NUP*.93)]*q*.92-t[ie]*.035*q*q; dr = ta+B[ie]*q*.42; dr /= np.linalg.norm(dr); un.append((o-dr*.012, dr))
    return P, (U, V, dd, ded, vao), un
def cor_pata(U, V, dd, ded, vao, d):
    p = np.stack([U*12, np.cos(2*np.pi*V)*2.4, np.sin(2*np.pi*V)*2.4], -1); n = fbm(p, 4); n2 = fbm(p*4+9, 3)
    esc = mix(lin((84, 84, 80)), lin((118, 111, 98)), ss(.3, .7, n)); c = mix(mix(TAN, ROSA, .35*n), esc, ss(.0, .24, U+.25*(n-.5)))
    c = mix(c, lin((66, 64, 62)), .45*ss(.5, .7, n2)*ss(.3, .5, U)); c = mix(c, lin((60, 58, 56)), .45*ded)
    c = mix(c, lin((46, 38, 32)), .72*np.clip(-dd/.010, 0, 1)); return mix(c, lin((40, 36, 34)), .6*ded*vao)
NCU, NCV = 14, 14
def unha(o, dr, comp, r):
    s = np.linspace(0, 1, NCU); side = np.cross([0, 0, 1.], dr); side /= np.linalg.norm(side); up = np.cross(dr, side)
    C = o+dr*(s*comp)[:, None]+up*(.010*np.sin(s*np.pi)-.016*s**2)[:, None]; C[:, 2] = np.maximum(C[:, 2], CHAO+.003)
    rr = r*(1-s**1.7)+.0008; return tubo(C, np.tile(side, (NCU, 1)), np.tile(up, (NCU, 1)), rr, rr*.9, rr*.7, 2*np.ones(NCU), NCV)

# ---------- monta quadros como chaves de forma (o .blend anda sozinho)
fr = list(range(NF)); fases = [f/NF for f in fr]
def anima(nome, quadros, F, cor, mat):
    o = malha(nome, quadros[0], F, cor, mat); o.shape_key_add(name='base')
    for i, q in enumerate(quadros):
        k = o.shape_key_add(name=f'q{i:02d}'); k.data.foreach_set('co', (np.round(q.reshape(-1)*32768)/32768).astype('f'))   # arredonda para o .blend comprimir
        k.value = 0
        for f, v in ((i-1, 0.), (i, 1.), (i+1, 0.)):
            if 0 <= f < NF: k.value = v; k.keyframe_insert('value', frame=f)
    return o
res = [pescoco_cabeca(p) for p in fases]
U, V, dd = res[0][1]; cor = np.concatenate([cor_pescoco(U, V, dd, None), CAB_C])
anima('pescoco_cabeca', [r[0] for r in res], grade(NUC, NVC), cor, M_PELE)
for nome, c in PATAS.items():
    r = [pata(c, p) for p in fases]; d = c['tipo'] == 'd'
    anima(nome, [q[0] for q in r], grade(NUP, NVP), cor_pata(*r[0][1], d), M_PELE)
    n = len(r[0][2]); uq = [np.concatenate([unha(o, dr, .078 if d else .070, .0135) for o, dr in q[2]]) for q in r]
    F = np.concatenate([grade(NCU, NCV)+i*NCU*NCV for i in range(n)]); s = np.tile(np.repeat(np.linspace(0, 1, NCU), NCV), n)
    anima('unhas_'+nome, uq, F, mix(lin((38, 36, 36)), lin((196, 140, 72)), ss(.55, .92, s)), M_UNHA)
# olhos
for sd in (1, -1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=R_OLHO); o = bpy.context.object; o.name = 'olho%d' % sd
    v = np.array([q.co[:] for q in o.data.vertices])/R_OLHO; eixo = np.array([.30, sd*.92, .25]); eixo /= np.linalg.norm(eixo); a = np.arccos(np.clip(v @ eixo, -1, 1))
    cc = mix(lin((58, 62, 50)), lin((5, 5, 6)), ss(.55, .47, a)); cc = mix(cc, lin((22, 22, 22)), ss(.75, .88, a))
    at = o.data.color_attributes.new('cor', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[cc, np.ones(len(v))].astype('f').ravel())
    o.data.materials.append(M_OLHO); bpy.ops.object.shade_smooth(); o.rotation_mode = 'QUATERNION'
    from mathutils import Matrix
    for i, r in enumerate(res):
        Mh, nu = r[2]; o.location = nu+Mh @ np.array([OLHO_T, sd*(OLHO_Y-.004), OLHO_Z-.002]); o.rotation_quaternion = Matrix(Mh.tolist()).to_quaternion()
        o.keyframe_insert('location', frame=i); o.keyframe_insert('rotation_quaternion', frame=i)
corpo.rotation_mode = 'QUATERNION'
from mathutils import Matrix
for i, p in enumerate(fases):
    R, T = corpo_pose(p); corpo.location = T; corpo.rotation_quaternion = Matrix(R.tolist()).to_quaternion()
    corpo.keyframe_insert('location', frame=i); corpo.keyframe_insert('rotation_quaternion', frame=i)
sc.frame_start = 0; sc.frame_end = NF-1; sc.render.fps = 15

# ---------- chao, luz, camera
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, CHAO)); chao = bpy.context.object; chao.name = 'chao'
mc = bpy.data.materials.new('chao'); mc.use_nodes = True; mc.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin((214, 180, 138)), 1)
mc.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; chao.data.materials.append(mc)
def luz(tipo, pos, alvo, e, cor, tam):
    l = bpy.data.lights.new('luz', tipo); l.energy = e; l.color = cor; o = bpy.data.objects.new('luz', l); sc.collection.objects.link(o); o.location = pos
    if tipo == 'SUN': l.angle = tam
    else: l.size = tam
    o.rotation_euler = (Vector(alvo)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
luz('SUN', (-3, -3.2, 5.2), (0, 0, 0), 2.7, (1, .955, .89), .16)
luz('AREA', (2.5, 4.5, 3.2), (0, 0, .1), 160, (.86, .95, 1), 3)      # contorno, separa do fundo escuro
luz('AREA', (-2, -5, .8), (-.2, 0, 0), 55, (1, .95, .9), 3)           # enche a sombra embaixo
w = bpy.data.worlds.new('ceu'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.74, .85, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
az, el, D = math.radians(24), math.radians(15), 9.
alvo = Vector((-.17, 0, -.025)); cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co); sc.camera = co
co.location = alvo+Vector((-math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el)))*D
co.rotation_euler = (alvo-co.location).to_track_quat('-Z', 'Y').to_euler(); cam.sensor_width = 36; cam.lens = 36*D/2.95
r = sc.render; r.engine = 'CYCLES'; r.resolution_x = LARG; r.resolution_y = int(round(LARG*.46/2)*2); r.film_transparent = True
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .22
cy = sc.cycles; cy.samples = AMOS; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.seed = 3; r.use_persistent_data = True
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'HIP'; pr.get_devices()
    hip = [d for d in pr.devices if d.type == 'HIP']
    for d in pr.devices: d.use = d.type == 'HIP'
    if hip: cy.device = 'GPU'
    print('GPU', [d.name for d in hip])
except Exception as e: print('CPU', e)
if SALVA:
    bpy.context.preferences.filepaths.save_version = 0; chao.visible_camera = False; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(AQUI, 'tartaruga.blend'), compress=True)
if QUAIS != 'nada':
    qs = fr if QUAIS == 'todos' else [int(q) for q in QUAIS.split(',')]
    bichos = [o for o in sc.objects if o.type == 'MESH' and o is not chao]
    chao.visible_camera = False
    for f in qs:
        sc.frame_set(f); r.filepath = os.path.join(OUT, f'b{f:02d}.png'); bpy.ops.render.render(write_still=True)
    chao.visible_camera = True; chao.is_shadow_catcher = True; r.resolution_percentage = 50
    for o in bichos: o.visible_camera = False
    for f in qs:
        sc.frame_set(f); r.filepath = os.path.join(OUT, f's{f:02d}.png'); bpy.ops.render.render(write_still=True)
