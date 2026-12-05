"""Save the public GitHub contribution calendar. Standard library only."""

import argparse
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'data' / 'activity.json'


def validate_snapshot(snapshot, username):
    """Reject incomplete data instead of drawing missing days as zero activity."""
    if snapshot['schema_version'] != 1 or snapshot['username'] != username:
        raise ValueError('Activity snapshot does not match this profile.')
    days = snapshot['days']
    if not 365 <= len(days) <= 371:
        raise ValueError('Expected a complete year of contribution days.')
    previous = None
    total = 0
    for day in days:
        current = date.fromisoformat(day['date'])
        if previous is not None and current != previous + timedelta(days=1):
            raise ValueError('Contribution dates must be consecutive and unique.')
        count, level = day['count'], day['level']
        if type(count) is not int or count < 0 or type(level) is not int or not 0 <= level <= 4:
            raise ValueError('Invalid contribution count or intensity.')
        if (count == 0) != (level == 0):
            raise ValueError('Contribution count and intensity disagree.')
        previous = current
        total += count
    if type(snapshot['total']) is not int or total != snapshot['total']:
        raise ValueError('Daily contributions do not match the calendar total.')
    if snapshot['source_url'] != f'https://github.com/users/{username}/contributions':
        raise ValueError('Unexpected contribution source.')
    fetched_at = datetime.fromisoformat(snapshot['fetched_at'].replace('Z', '+00:00'))
    if fetched_at.tzinfo is None or previous > fetched_at.date():
        raise ValueError('Invalid snapshot timestamp.')
    return snapshot


class CalendarParser(HTMLParser):
    """Read each calendar cell and its accessible, exact-count tooltip."""

    def __init__(self):
        super().__init__()
        self.cells = []
        self.tooltips = {}
        self.heading = []
        self.tooltip_id = None
        self.in_heading = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'td' and 'data-date' in attrs and 'data-level' in attrs:
            self.cells.append(attrs)
        if tag == 'tool-tip' and attrs.get('for'):
            self.tooltip_id = attrs['for']
            self.tooltips[self.tooltip_id] = []
        if tag == 'h2' and attrs.get('id') == 'js-contribution-activity-description':
            self.in_heading = True

    def handle_data(self, text):
        if self.tooltip_id is not None:
            self.tooltips[self.tooltip_id].append(text)
        if self.in_heading:
            self.heading.append(text)

    def handle_endtag(self, tag):
        if tag == 'tool-tip':
            self.tooltip_id = None
        if tag == 'h2':
            self.in_heading = False

    def snapshot(self, username, fetched_at):
        heading = ' '.join(''.join(self.heading).split())
        total_match = re.fullmatch(r'([\d,]+) contributions? in the last year', heading)
        if total_match is None:
            raise ValueError('GitHub did not return the expected contribution calendar.')
        days = []
        for cell in self.cells:
            tip = ' '.join(''.join(self.tooltips.get(cell.get('id'), [])).split())
            match = re.match(r'^(No|[\d,]+) contributions? on ', tip)
            if match is None:
                raise ValueError(f'Missing exact contribution count for {cell["data-date"]}.')
            days.append({
                'date': cell['data-date'],
                'count': 0 if match[1] == 'No' else int(match[1].replace(',', '')),
                'level': int(cell['data-level']),
            })
        snapshot = {
            'schema_version': 1,
            'username': username,
            'source_url': f'https://github.com/users/{username}/contributions',
            'fetched_at': fetched_at,
            'total': int(total_match[1].replace(',', '')),
            'days': sorted(days, key=lambda day: day['date']),
        }
        return validate_snapshot(snapshot, username)


def refresh(username, output=SNAPSHOT):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}', username):
        raise ValueError('Invalid GitHub username.')
    request = Request(
        f'https://github.com/users/{username}/contributions',
        headers={'User-Agent': 'github-profile-calendar', 'Accept': 'text/html', 'Accept-Language': 'en-US'},
    )
    with urlopen(request, timeout=30) as response:
        html = response.read().decode('utf-8')
    parser = CalendarParser()
    parser.feed(html)
    snapshot = parser.snapshot(username, datetime.now(timezone.utc).isoformat(timespec='seconds'))
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix('.tmp')
    temporary.write_text(json.dumps(snapshot, indent=2) + '\n', encoding='utf-8', newline='\n')
    temporary.replace(output)
    return snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=SNAPSHOT)
    args = parser.parse_args()
    username = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))['username']
    try:
        snapshot = refresh(username, args.output)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f'Could not refresh activity; the previous snapshot is unchanged: {error}\n')
    print(f'Saved {snapshot["total"]:,} contributions across {len(snapshot["days"])} days.')


if __name__ == '__main__':
    main()
