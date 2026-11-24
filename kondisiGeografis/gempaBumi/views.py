import json
from urllib.error import URLError
from urllib.request import Request, urlopen

from django.shortcuts import render


BMKG_URL = 'https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json'


def _koordinat(value):
    """Ubah koordinat BMKG seperti '6.2 LS' menjadi angka desimal."""
    try:
        angka, arah = str(value).replace(',', '.').split()[:2]
        hasil = float(angka)
        if arah.upper() in {'LS', 'BB'}:
            hasil *= -1
        return hasil
    except (TypeError, ValueError):
        return None


def _ambil_gempa():
    request = Request(BMKG_URL, headers={'User-Agent': 'WebGIS Praktikum Django'})
    with urlopen(request, timeout=10) as response:
        payload = json.load(response)

    data = payload.get('Infogempa', {}).get('gempa', [])[:15]
    return [{
        'tanggal': item.get('Tanggal', '-'),
        'jam': item.get('Jam', '-'),
        'lintang': item.get('Lintang', '-'),
        'bujur': item.get('Bujur', '-'),
        'latitude': _koordinat(item.get('Lintang')),
        'longitude': _koordinat(item.get('Bujur')),
        'magnitude': item.get('Magnitude', '-'),
        'kedalaman': item.get('Kedalaman', '-'),
        'wilayah': item.get('Wilayah', '-'),
        'potensi': item.get('Potensi', '-'),
        'dirasakan': item.get('Dirasakan', '-'),
        'shakemap': item.get('Shakemap', ''),
    } for item in data]


def gempaterkini(request):
    gempa = []
    error = ''
    try:
        gempa = _ambil_gempa()
    except (OSError, URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError):
        error = 'Data BMKG belum dapat diambil. Periksa koneksi internet lalu muat ulang halaman.'

    return render(request, 'gempabumi/gempaterkini.html', {
        'gempa': gempa,
        'error': error,
    })
