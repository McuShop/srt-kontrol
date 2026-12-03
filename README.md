# SRT Kontrol

A free, open-source SubRip (.srt) subtitle validator for video creators and accessibility workflows. No third-party dependencies. The browser interface supports English and Turkish, with subtitle content processed locally.

## Browser version

The browser app is in [docs/](docs/). To enable public hosting, configure GitHub Pages to publish from the main branch and /docs folder. English is the default; select Türkçe to switch languages.

To preview locally, run:

```sh
python -m http.server 8000 --directory docs
```

Then visit http://localhost:8000/ in your browser.

## Command-line usage

Requires Python 3.9 or later. CLI diagnostics currently use Turkish.

```sh
python srt_kontrol.py ornek.srt
```

Exit codes: 0 valid, 1 validation errors, 2 file reading error.

## Validation

Checks sequential cue numbering, timestamps, start/end order, overlap and missing subtitle text. Supports UTF-8 and UTF-8 BOM. This is a strict SRT subset checker; intentional overlaps and positioning extensions are not supported. It does not automatically repair subtitles. The browser limits inputs to 5 MiB.

## Tests

```sh
python -m unittest discover -s tests
node --test tests/web.test.mjs
```

## Contributing

Real-world bug reports and improvements are welcome. Please remove sensitive information from examples and add regression tests for fixes.

## Roadmap

- Optional reading-speed and line-length checks.
- Evaluate WebVTT support.
- Improve based on genuine user feedback.

Early-stage project; adoption and ecosystem impact have not yet been established.

## Türkçe

SRT Kontrol ücretsiz, açık kaynaklı bir altyazı denetleyicisidir. Web arayüzündeki Türkçe bağlantısıyla dil değiştirebilirsiniz. Dosyalar tarayıcıda işlenir. Zaman kodu, sıra numarası, çakışma ve boş metin hatalarını denetler.

## License

[MIT](LICENSE)
