# SRT Kontrol

Türkçe hata mesajlarıyla çalışan, çevrimdışı ve bağımlılıksız bir SubRip (.srt) altyazı denetleyicisi. Video üreticileri ve altyazı hazırlayanlar için basit bir Python komut satırı aracı. / A small offline SubRip subtitle validator with Turkish diagnostics for video creators.

## Kullanım / Usage

Python 3.9+ yeterlidir; üçüncü taraf paket gerekmez.

```sh
python srt_kontrol.py ornek.srt
python -m unittest discover -s tests
```

Çıkış kodu: 0 başarılı, 1 altyazı hatası, 2 dosya okuma hatası. UTF-8 ve UTF-8 BOM desteklenir. Sıralı blok numarası, zaman kodu, başlangıç/bitiş sırası, çakışma ve boş metin kontrol edilir. Bu araç katı bir SRT alt kümesini denetler; konum ekleri ve bilerek çakıştırılmış altyazılar desteklenmez. Otomatik düzeltme veya video işleme yapmaz.

Exit status: 0 valid, 1 validation errors, 2 input error. This is a strict SRT subset checker, not a full subtitle renderer. Intentional overlaps and positioning extensions are not supported.

## Katkı / Contributing

Hata örneğini kişisel veri olmadan paylaşın. Düzeltmelere ilgili testleri ekleyin. / Provide a minimal non-sensitive reproduction and add regression tests.

## Yol haritası / Roadmap

- İsteğe bağlı satır uzunluğu ve okuma hızı denetimi.
- WebVTT desteğinin değerlendirilmesi.
- Gerçek kullanıcı geri bildirimlerine dayalı iyileştirmeler.

Early-stage project. Adoption and ecosystem impact have not yet been established.

License: MIT.
