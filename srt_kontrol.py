"""Small, offline SubRip subtitle checker."""
import argparse
import re
import sys
from pathlib import Path

STAMP = r'([0-9]{2,}):([0-5][0-9]):([0-5][0-9]),([0-9]{3})'
TIMING = re.compile(STAMP + r'\s+-->\s+' + STAMP)


def validate(text):
    """Return a list of Turkish diagnostics for strict, sequential SRT cues."""
    text = text.removeprefix('\ufeff').replace('\r\n', '\n').replace('\r', '\n').strip()
    if not text:
        return ['Dosya boş.']
    errors = []
    previous_end = None
    for index, block in enumerate(re.split(r'\n[ \t]*\n(?:[ \t]*\n)*', text), 1):
        lines = block.splitlines()
        if lines[0].strip() != str(index):
            errors.append(f'Blok {index}: sıra numarası {index} olmalı.')
        match = TIMING.fullmatch(lines[1].strip()) if len(lines) > 1 else None
        if not match:
            errors.append(f'Blok {index}: geçersiz zaman kodu.')
        else:
            values = tuple(map(int, match.groups()))
            def ms(v):
                h, m, s, milli = v
                return ((h * 60 + m) * 60 + s) * 1000 + milli
            start, end = ms(values[:4]), ms(values[4:])
            if end <= start:
                errors.append(f'Blok {index}: bitiş başlangıçtan sonra olmalı.')
            else:
                if previous_end is not None and start < previous_end:
                    errors.append(f'Blok {index}: önceki altyazıyla çakışma veya zaman sırası hatası.')
                previous_end = max(previous_end or 0, end)
        if not any(line.strip() for line in lines[2:]):
            errors.append(f'Blok {index}: altyazı metni yok.')
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description='Türkçe SRT altyazı denetleyicisi')
    parser.add_argument('file', type=Path)
    args = parser.parse_args(argv)
    try:
        errors = validate(args.file.read_text(encoding='utf-8-sig'))
    except (OSError, UnicodeError) as exc:
        print(f'Dosya okunamadı: {exc}', file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print('Altyazı kontrolü başarılı.')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
