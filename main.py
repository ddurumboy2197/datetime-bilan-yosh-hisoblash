from datetime import datetime

def hisoblash(tugilgan_sana):
    hozirgi_sana = datetime.now()
    tugilgan_sana = datetime.strptime(tugilgan_sana, "%Y-%m-%d")
    yosh = hozirgi_sana.year - tugilgan_sana.year
    if (hozirgi_sana.month, hozirgi_sana.day) < (tugilgan_sana.month, tugilgan_sana.day):
        yosh -= 1
    return yosh

print(hisoblash("1990-01-01"))
