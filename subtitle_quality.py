"""Dependency-free subtitle quality checks for SRT and a subset of WebVTT."""
from dataclasses import dataclass
import re
import math

@dataclass(frozen=True)
class Issue:
    cue: int
    code: str
    severity: str
    message: str

SRT_STAMP = r'[0-9]{2,9}:[0-5][0-9]:[0-5][0-9],[0-9]{3}'
VTT_STAMP = r'(?:[0-9]{2,9}:)?[0-5][0-9]:[0-5][0-9]\.[0-9]{3}'

def milliseconds(stamp):
    parts = stamp.replace(',', '.').split(':')
    seconds, fraction = parts[-1].split('.')
    return (int(parts[0]) * 3600000 if len(parts) == 3 else 0) + int(parts[-2])*60000 + int(seconds)*1000 + int(fraction)


def inspect_subtitles(text, *, format='auto', max_cps=None, max_line_length=None):
    """Return structured errors and optional readability warnings; no I/O."""
    if format not in ('auto', 'srt', 'vtt'):
        raise ValueError('Unsupported format')
    for threshold in (max_cps, max_line_length):
        if threshold is not None and (not math.isfinite(threshold) or threshold <= 0):
            raise ValueError('Thresholds must be positive and finite')
    text = text.removeprefix('\ufeff').replace('\r\n', '\n').replace('\r', '\n')
    header = re.fullmatch(r'WEBVTT(?:[ \t]+[^\n]*)?', text.split('\n', 1)[0])
    vtt = format == 'vtt' or (format == 'auto' and bool(header))
    issues = []
    def add(cue, code, message, severity='error'):
        issues.append(Issue(cue, code, severity, message))
    if vtt:
        if not header or '-->' in header.group():
            add(0, 'header', 'Missing or invalid WEBVTT header.')
            return issues
        separator = re.search(r'\n[ \t]*\n', text)
        if not separator and text.rstrip() != header.group().rstrip():
            add(0, 'header', 'Expected a blank line after WebVTT header.')
            return issues
        text = text[separator.end():] if separator else ''
    if not text.strip():
        if not vtt:
            add(0, 'empty', 'Subtitle file is empty.')
        return issues
    stamp = VTT_STAMP if vtt else SRT_STAMP
    pattern = re.compile(r'(' + stamp + r')[ \t]+-->[ \t]+(' + stamp + r')' + (r'(?:[ \t]+[^\n]+)?' if vtt else ''))
    previous_start = previous_end = -1
    cue = 0
    for block in re.split(r'\n[ \t]*\n(?:[ \t]*\n)*', text.strip()):
        lines = block.splitlines()
        if vtt and (re.match(r'^NOTE(?:[ \t]|$)', lines[0]) or lines[0] in ('STYLE', 'REGION')):
            continue
        cue += 1
        pos = 0 if vtt and '-->' in lines[0] else 1
        if not vtt and lines[0].strip() != str(cue):
            add(cue, 'sequence', f'Expected cue number {cue}.')
        match = pattern.fullmatch(lines[pos].strip()) if len(lines) > pos else None
        duration = 0
        if not match:
            add(cue, 'timestamp', 'Invalid timestamp.')
        else:
            start, end = map(milliseconds, match.groups())
            duration = end - start
            if duration <= 0:
                add(cue, 'interval', 'End time must follow start time.')
            else:
                if start < previous_start:
                    add(cue, 'order', 'Cue starts before an earlier cue.')
                if not vtt and start < previous_end:
                    add(cue, 'overlap', 'Overlapping SRT cue.')
                previous_start = max(previous_start, start)
                previous_end = max(previous_end, end)
        captions = [re.sub(r'<[^>]*>', '', line).strip() for line in lines[pos+1:]]
        if not any(captions):
            add(cue, 'caption', 'Missing subtitle text.')
        if max_line_length is not None and any(len(line) > max_line_length for line in captions):
            add(cue, 'line_length', 'Caption exceeds line-length threshold.', 'warning')
        if max_cps is not None and duration > 0 and len(' '.join(captions)) * 1000 / duration > max_cps:
            add(cue, 'reading_speed', 'Caption exceeds reading-speed threshold.', 'warning')
    return issues
