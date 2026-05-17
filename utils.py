"""Helper functions for entity extraction and cross-referencing."""

import re
import requests
from fuzzywuzzy import fuzz

# ── Entity extraction patterns ────────────────────────────────────────
YEAR_PATTERN = r'\b(1[89]\d{2}|20[0-2]\d)\b'  # 1800-2029
NAME_PATTERN_PATTERN = r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s*\d{4}\b'
LOCATION_PATTERN = r'\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)*)\b(?:,\s*[A-Z]{2})?'  # crude city/place

def extract_entities(text):
    """Return dict with lists of years, dates, and potential place names."""
    years = list(set(re.findall(YEAR_PATTERN, text)))
    dates = list(set(re.findall list(set(re.findall(DATE_PATTERN, text)))
    # Simple heuristic: capitalized words that are not at start of sentence
    words = re.findall(r'\b[A-Z][a-z]+\b', text)
    # Filter out common false positives
    stopwords = {'The', 'This', 'That', 'It', 'I', 'You', 'He', 'She', 'They', 'We', 'A', 'An', 'And', 'But', 'Or', 'For', 'With', 'As', 'At', 'By', 'To', 'In', 'On', 'Of', 'From', 'Is', 'Was', 'Were', 'Are', 'Been', 'Being', 'Have', 'Has', 'Had', 'Do', 'Does', 'Did', 'Will', 'Would', 'Can', 'Could', 'Shall', 'Should', 'May', 'Might', 'Must', 'Not', 'No', 'Yes', 'So', 'If', 'Then', 'Than', 'Then', 'Also', 'Very', 'Just', 'Very', 'Much', 'More', 'Most', 'Some', 'Any', 'Each', 'Every', 'Both', 'Few', 'Many', 'Other', 'Another', 'Such', 'Own', 'Same', 'Different', 'New', 'Old', 'First', 'Last', 'Next', 'Previous', 'Final', 'Initial', 'Major', 'Minor', 'Great', 'Little', 'High', 'Low', 'Long', 'Short', 'Big', 'Small', 'Large', 'Wide', 'Deep', 'True', 'False', 'Real', 'Full', 'Empty', 'Open', 'Closed', 'Public', 'Private', 'General', 'Specific', 'Common', 'Special', 'Simple', 'Complex', 'Modern', 'Ancient', 'Early', 'Late', 'Recent', 'Past', 'Future', 'Current', 'Previous', 'Following', 'Above', 'Below', 'Left', 'Right', 'Left', 'Top', 'Bottom', 'Middle', 'Center', 'American', 'British', 'French', 'German', 'Italian', 'Spanish', 'Russian', 'Chinese', 'Japanese', 'Indian', 'African', 'European', 'Asian', 'Latin', 'World', 'United', 'States', 'America', 'Europe', 'Africa', 'Asia', 'North', 'South', 'East', 'West', 'Central', 'International', 'National', 'Federal', 'Local', 'State', 'County', 'City', 'Town', 'Village', 'President', 'Prime', 'King', 'Queen', 'Prince', 'Princess', 'Duke', 'Duchess', 'Sir', 'Lord', 'Lady', 'Dr', 'Mr', 'Mrs', 'Ms', 'Miss', 'Prof', 'Rev', 'Gen', 'Col', 'Capt', 'Lt', 'Sgt', 'Cpl', 'Pvt', 'Sen', 'Rep', 'Gov', 'Mayor', 'Judge', 'Chief', 'Director', 'Manager', 'Chairman', 'CEO', 'CFO', 'CFO', 'COO', 'CTO', 'VP', 'SVP', 'EVP', 'AVP', 'MD', 'PhD', 'Esq', 'Jr', 'Sr', 'II', 'III', 'IV', 'V', 'Inc', 'Ltd', 'Corp', 'LLC', 'Ltd', 'Co', 'Dept', 'Univ', 'College', 'School', 'Institute', 'Center', 'Foundation', 'Association', 'Society', 'Group', 'Team', 'Committee', 'Council', 'Board', 'Bureau', 'Office', 'Agency', 'Commission', 'Authority', 'Corporation', 'Company', 'Organization', 'Government', 'Ministry', 'Department', 'Division', 'Section', 'Unit', 'Program', 'Project', 'Initiative', 'Plan', 'Strategy', 'Policy', 'Law', 'Act', 'Treaty', 'Agreement', 'Convention', 'Protocol', 'Standard', 'Rule', 'Regulation', 'Directive', 'Order', 'Decree', 'Resolution', 'Amendment', 'Article', 'Section', 'Clause', 'Paragraph', 'Part', 'Title', 'Chapter', 'Volume', 'Edition', 'Version', 'Release', 'Update', 'Build', 'Revision', 'Draft', 'Copy', 'Original', 'Master', 'Duplicate', 'Reproduction', 'Facsimile', 'Transcript', 'Recording', 'Document', 'File', 'Record', 'Archive', 'Library', 'Museum', 'Gallery', 'Exhibit', 'Collection', 'Database', 'Repository', 'Index', 'Catalog', 'List', 'Register', 'Inventory', 'Directory', 'Roster', 'Schedule', 'Calendar', 'Timeline', 'Chronology', 'Sequence', 'Series', 'Set', 'Group', 'Batch', 'Cluster', 'Category', 'Class', 'Type', 'Kind', 'Sort', 'Variety', 'Form', 'Style', 'Mode', 'Method', 'System', 'Process', 'Procedure', 'Technique', 'Approach', 'Strategy', 'Tactic', 'Plan', 'Scheme', 'Design', 'Pattern', 'Model', 'Template', 'Framework', 'Structure', 'Architecture', 'Design', 'Layout', 'Format', 'Configuration', 'Arrangement', 'Organization', 'Order', 'Sequence', 'Hierarchy', 'Network', 'Web', 'Grid', 'Matrix', 'Array', 'Chain', 'Ring', 'Circle', 'Cycle', 'Loop', 'Spiral', 'Helix', 'Wave', 'Pulse', 'Beat', 'Rhythm', 'Flow', 'Stream', 'Current', 'Tide', ' 'Drift', 'Trend', 'Movement', 'Shift', 'Change', 'Transition', 'Transformation', 'Evolution', 'Development', 'Growth', 'Expansion', 'Contraction', 'Reduction', 'Increase', 'Decrease', 'Rise', 'Fall', 'Drop', 'Surge', 'Spike', 'Peak', 'Valley', 'Plateau', 'Cliff', 'Edge', ' 'Brink', 'Verge', 'Threshold', 'Limit', 'Boundary', 'Border', 'Frontier', 'Perimeter', 'Circumference', ' 'Periphery', 'Margin', 'Fringe', 'Outskirts', 'Suburbs', 'Hinterland', 'Interior', 'Heart', 'Core', 'Center', ' 'Nucleus', 'Hub', 'Focus', 'Epicenter', ' 'Hotspot', 'Flashpoint', ' 'Crucible', 'Melting', 'Pot', 'Cauldron', 'Forge', ' 'Anvil', 'Hammer', ' 'mer', ' 'Chisel', ' 'Tool', ' 'Instrument', ' 'Implement', ' 'Device', ' 'Apparatus', ' 'Machine', ' 'Engine', ' 'Motor', ' 'Generator', ' 'Turbine', ' 'Reactor', ' 'Converter', ' 'Transformer', ' 'Processor', ' 'Controller', ' 'Regulator', ' 'Governor', ' 'Modulator', ' 'Amplifier', ' 'Filter', ' 'Rectifier', ' 'Inverter', ' 'Oscillator', ' 'Transmitter', ' 'Receiver', ' 'Antenna', ' 'Sensor', ' 'Detector', ' 'Scanner', ' 'Reader', ' 'Writer', ' 'Printer', ' 'Display', ' 'Monitor', ' 'Screen', ' 'Panel', ' 'Board', ' 'Card', ' 'Chip', ' 'Module', ' 'Unit', ' 'Assembly', ' 'System', ' 'Network', ' 'Bus', ' 'Link', ' 'Channel', ' 'Port', ' 'Port', ' 'Interface', ' 'Adapter', ' 'Converter', ' 'Bridge', ' 'Router', ' 'Switch', ' 'Hub', ' 'Repeater', ' 'Amplifier', ' 'Extender', ' 'Booster', ' 'Coupler', ' 'Splitter', ' 'Combiner', ' 'Multiplexer', ' 'Demultiplexer', ' 'Encoder', ' 'Decoder', ' 'Codec', ' 'Modem', ' 'Transceiver', ' 'Transponder', ' 'Beacon', ' 'Beeper', ' 'Pager', ' 'Phone', ' 'Cell', ' 'Mobile', ' 'Handset', ' 'Headset', ' 'Microphone', ' 'Speaker', ' 'Earphone', ' 'Headphone', ' 'Earbud', ' 'Amplifier', ' 'Mixer', ' 'Equalizer', ' 'Crossover', ' 'Limiter', ' 'Compressor', ' 'Expander', ' 'Gate', ' 'Filter', ' 'Reverb', ' 'Delay', ' 'Echo', ' 'Chorus', ' 'Flanger', ' 'Phaser', ' 'Vibrato', ' 'Tremolo', ' 'Pitch', ' 'Shifter', ' 'Harmonizer', ' 'Vocoder', ' 'Synthesizer', ' 'Sampler', ' 'Sequencer', ' 'Drum', ' 'Machine', ' 'Keyboard', ' 'Synthesizer', ' 'Piano', ' 'Organ', ' 'Guitar', ' 'Bass', ' 'Violin', ' 'Cello', ' ' 'Flute', ' 'Clarinet', ' 'Oboe', ' 'Bassoon', ' 'Saxophone', ' 'Trumpet', ' 'Trombone', ' 'French', ' 'Horn', ' 'Tuba', ' ' 'Euphonium', ' 'Baritone', ' 'Sousaphone', ' 'Cornet', ' 'Flugelhorn', ' 'Piccolo', ' ' 'Alto', ' 'Tenor', ' 'Baritone', ' 'Bass', ' 'Soprano', ' 'Mezzo', ' 'Contralto', ' 'Countertenor', ' 'Castrato', ' 'Falsetto', ' 'Head', ' 'Voice', ' 'Chest', ' ' 'Mix', ' 'Belt', ' ' 'Vibrato', ' ' 'Trill', ' ' 'Mordent', ' ' 'Turn', ' ' 'Grace', ' ' 'Note', ' ' 'Chord', ' ' 'Arpeggio', ' ' 'Scale', ' ' 'Mode', ' ' 'Key', ' ' 'Signature', ' ' 'Time', ' ' 'Meter', ' ' 'Rhythm', ' ' 'Tempo', ' ' 'Dynamics', ' ' 'Articulation', ' ' 'Phrasing', ' ' 'Expression', ' ' 'Interpretation', ' ' 'Performance', ' ' 'Practice', ' ' 'Rehearsal', ' ' 'Recording', ' ' 'Production', ' ' 'Mastering', ' ' 'Mixing', ' ' 'Editing', ' ' 'Arrangement', ' ' 'Composition', ' ' 'Song', ' ' 'Piece', ' ' 'Work', ' ' 'Opus', ' ' 'Number', ' ' 'Catalog', ' ' ' 'Thematic', ' ' 'Index', ' ' ' 'RISM', ' ' ' 'RILM', ' ' ' 'RIPM', ' ' ' 'IMSLP', ' ' ' 'CPDL', ' ' ' 'Choral', ' ' ' 'Public', ' ' 'Domain', ' ' ' 'Copyright', ' ' ' 'License', ' ' ' 'Royalty', ' ' ' 'Performance', ' ' ' 'Right', ' ' ' 'Mechanical', ' ' ' 'Synchronization', ' ' ' 'Master', ' ' ' 'Use', ' ' ' 'Grand', ' ' ' 'Small', ' ' ' 'Performing', ' ' ' 'Rights', ' ' ' 'Organization', ' ' ' 'ASCAP', ' ' ' 'BMI', ' ' ' 'SESAC', ' ' ' 'SOCAN', ' ' ' 'PRS', ' ' ' 'GEMA', ' ' ' 'JASRAC', ' ' ' 'APRA', ' ' ' 'AMCOS', ' ' ' ' 'Harry', ' ' 'Fox', ' ' 'Agency', ' ' ' ' 'Copyright', ' ' ' 'Clearance', ' ' ' 'Center', ' ' ' ' 'Music', ' ' ' 'Publishing', ' ' ' ' 'Record', ' ' ' 'Label', ' ' ' ' 'Distributor', ' ' ' ' 'Wholesaler', ' ' ' ' 'Retailer', ' ' ' ' ' ' ' 'Streaming', ' ' ' ' 'Service', ' ' ' ' 'Platform', ' ' ' ' 'Store', ' ' ' ' ' 'iTunes', ' ' ' ' 'Spotify', ' ' ' ' 'Apple', ' ' ' 'Music', ' ' ' ' 'Amazon', ' ' ' ' 'Music', ' ' ' ' 'Google', ' ' ' ' 'Play', ' ' ' ' 'YouTube', ' ' ' ' 'Music', ' ' ' ' 'SoundCloud', ' ' ' ' 'Bandcamp', ' ' ' ' ' 'Tidal', ' ' ' ' ' 'Deezer', ' ' ' ' ' 'Pandora', ' ' ' ' ' 'SiriusXM', ' ' ' ' ' 'Radio', ' ' ' ' ' 'Podcast', ' ' ' ' ' 'Audiobook', ' ' ' ' ' ' ' ' '']
    places = [w for w in words if w not in stopwords and len(w) > 2]
    return {'years': years, 'dates': dates, 'places': places[:20]}

def verify_entity(entity, entity_type='place'):
    """Query Wikipedia API to check if entity exists and get a snippet."""
    if entity_type == 'year':
        return {'entity': entity, 'exists': True, 'snippet': 'Year is within range.'}
    params = {
        'action': 'query',
        'format': 'json',
        'titles': entity,
        'prop': 'extracts',
        'exintro': True,
        'explaintext': True,
        'redirects': 1,
    }
    try:
        resp = requests.get('https://en.wikipedia.org/w/api.php', params=params, timeout=10)
        data = resp.json()
        pages = data.get('query', {}).get('pages', {})
        for page_id, page in pages.items():
            if page_id == '-1':
                return {'entity': entity, 'exists entity, '': False, 'snippet': 'No Wikipedia page found.'}
            snippet = page.get('extract', '')[:300]
            return {'entity': entity, 'exists': True, 'snippet': snippet}
    except Exception as e:
        return {'entity': entity, 'exists': None, 'snippet': f'Lookup failed: {str(e)}'}

def cross_reference_transcript(text):
    """Main function: extract entities, verify each, return HTML fact-check panel."""
    entities = extract_entities(text)
    results = []
    for place in entities['places']:
        res = verify_entity(place, 'place')
        results.append(res)
    for year in entities['years']:
        res = verify_entity(year, 'year')
        results.append(res)
    for date in entities['dates']:
        res = verify_entity(date, 'date')
        results.append(res)

    # Build HTML
    if not results:
        return "<div style='padding:8px;color:#888;'>No entities detected to verify in the last reply.</div>"

    html = '<div style="padding:8px;background:#f9f9f9;border-radius:8px;font-size:14px;">'
    html += '<h4 style="margin:0 0 8px;">🔍 Fact-Check Results</h4>'
    for r in results[:15]:  # limit display
        status = '✅' if r['exists'] else ('❌' if r['exists'] is False else '⚠️')
        html += f'<div style="margin:4px 0;"><strong>{r["entity"]}</strong> {status} — {r["snippet"][:100]}</div>'
    if len(results) > 15:
        html += f'<div style="color:#888;">... and {len(results)-15} more</div>'
    html += '</div>'
    return html

def format_fact_check(entity, status, detail):
    """Legacy helper, kept for compatibility."""
    return f"{entity}: {status} — {detail}"
