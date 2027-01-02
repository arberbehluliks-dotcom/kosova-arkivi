#!/usr/bin/env python3
"""Porta e vetme para commit-it/publikimit: ekzekuton të gjitha kontrollet dhe del me kod ≠ 0 nëse ndonjëri dështon.
Përdorim: python3 motor/kontrollo_gjithcka.py && git commit ..."""
import subprocess, sys, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
def run(emri, cmd, cwd=R, ok=lambda r: r.returncode == 0):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    good = ok(r); print(("✅ " if good else "❌ ") + emri)
    if not good: print((r.stdout + r.stderr)[-1500:])
    return good
res = [
  run("Integriteti (JSON, JavaScript, lidhjet, burimet, miliardët, «Drenas»)", ["python3", "motor/kontrollo_te_dhenat.py"]),
  run("Ndërtimi përputhet me burimet", ["python3", "motor/ndertimi.py", "--kontrollo"], ok=lambda r: r.stdout.strip().endswith("OK")),
  run("Testet e motorit", ["python3", "test_motor.py"], cwd=R / "motor", ok=lambda r: r.returncode == 0 and all(l.startswith("OK") or not l.strip() for l in r.stdout.splitlines())),
  run("Gatishmëria për dyqanet", ["python3", "motor/kontrollo_dyqanet.py"], ok=lambda r: "Gati për dyqanet" in r.stdout),
  run("«Pyete Kosovën» (regresion + pyetje të arta)", ["python3", "motor/test_pyete.py"]),
  run("Kartat «Kosova sot» janë të thjeshta", ["python3", "motor/test_kartat.py"]),
  run("Premtimet dhe ndryshimet në një faqe", ["python3", "motor/test_qeveria.py"]),
  run("Asnjë e dhënë nuk humbet (krahasim me versionin e fundit)", ["python3", "motor/test_humbjet.py"]),
  run("Tekstet e vjetruara gjenden vetë", ["python3", "motor/test_vjeteruar.py"]),
  run("Të dhënat e plota te «Për hulumtues»", ["python3", "motor/test_hulumtues.py"]),
  run("Partitë: pyetjet, krahasimi, kërkimi dhe id pa dyfishim", ["python3", "motor/test_partite.py"]),
  run("Asnjë fjalë e prerë në telefon", ["python3", "motor/test_fjalet.py"]),
  run("Prekja e një komune i hap të dhënat e saj", ["python3", "motor/test_prekjet.py"]),
  run("Të ndjekurat dhe Raporto gabim", ["python3", "motor/test_ndiq.py"]),
  run("Njoftimet në telefon", ["python3", "motor/test_njoftimet.py"]),
  run("Raporti sipas porosisë dhe përdoruesit", ["python3", "motor/test_raporti.py"]),
  run("Siguria (kodi i huaj, korniza, CSP)", ["python3", "motor/test_siguria.py"]),
  run("Kërkimi në dokumente", ["python3", "motor/test_kerkimi.py"]),
]
print("\nTË GJITHA KALUAN" if all(res) else "\nKA GABIME: mos bëj commit"); sys.exit(0 if all(res) else 1)
