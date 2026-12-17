"""CLI Python pemformat nomor HP Indonesia menjadi format internasional WhatsApp 62 dan tautan wa.me."""
import argparse,re
def format_wa(nomor):
    d=re.sub(r"\D","",nomor)
    if d.startswith("0"): d="62"+d[1:]
    elif d.startswith("8"): d="62"+d
    if not d.startswith("62") or not 10<=len(d)<=15: raise ValueError("nomor tidak valid")
    return d,"https://wa.me/"+d
def main():
    p=argparse.ArgumentParser(description="Format nomor WhatsApp"); p.add_argument("nomor"); a=p.parse_args()
    n,link=format_wa(a.nomor); print(f"Nomor: {n}\nTautan: {link}")
if __name__=="__main__": main()
