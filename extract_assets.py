"""Mengambil gambar template sertifikat dan tanda tangan dari Index.html Apps Script.
Pakai:  python extract_assets.py Index.html
Hasil:  template.jpg dan ttd.png (taruh di folder yang sama dengan index.html di GitHub)
"""
import re, base64, sys

src = open(sys.argv[1] if len(sys.argv) > 1 else 'Index.html', encoding='utf-8').read()

def grab(pattern, out):
    m = re.search(pattern, src)
    if not m:
        print('TIDAK KETEMU:', out)
        return
    open(out, 'wb').write(base64.b64decode(m.group(1)))
    print('dibuat:', out)

grab(r"tpl\.src='data:image/jpeg;base64,([A-Za-z0-9+/=]+)'", 'template.jpg')
grab(r"SIGDATA='data:image/png;base64,([A-Za-z0-9+/=]+)'", 'ttd.png')
