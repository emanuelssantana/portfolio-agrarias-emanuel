"""Monta wordpress/portfolio-agrarias-emanuel.zip com o plugin e o site."""
import zipfile,pathlib
P=pathlib.Path('wordpress/portfolio-agrarias-emanuel'); Z=pathlib.Path('wordpress/portfolio-agrarias-emanuel.zip')
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(P.rglob('*')):
        if f.is_file(): z.write(f,'portfolio-agrarias-emanuel/'+f.relative_to(P).as_posix())
    for f in sorted(pathlib.Path('site').rglob('*')):
        if f.is_file(): z.write(f,'portfolio-agrarias-emanuel/site/'+f.relative_to('site').as_posix())
    z.write('LICENCAS.md','portfolio-agrarias-emanuel/LICENCAS.md')
print(Z,Z.stat().st_size,len(zipfile.ZipFile(Z).namelist()))
