"""The profile's one accent colour. Change ACCENT to switch the cards, the graphs and the snake.
The README footer is drawn elsewhere: paste the footer= line this prints into it."""
import os

ACCENT = os.environ.get('ACCENT', 'champagne')
# dark to bright: five steps of the metal, then its highlight
METALS = {
    'champagne': ['#33291A', '#5C4C2E', '#8E7A4E', '#BBA672', '#E2CF9C', '#FFF8E1'],
    'titanium':  ['#2C2B29', '#4C4A47', '#7A7773', '#A5A29D', '#CFCCC7', '#FFFFFF'],
    'rose-gold': ['#38201F', '#643D3D', '#976262', '#C48A88', '#EBB9B4', '#FFF0ED'],
    'gunmetal':  ['#2B212F', '#4B3B50', '#786282', '#A187A9', '#CBB1D1', '#FBF0FD'],
    'verdigris': ['#322A19', '#4F4B2F', '#5F7A5C', '#86AB8D', '#B2D3B7', '#F1FBF0'],
}
RAMP = METALS[ACCENT]
FLAT = RAMP[4]  # for things that take one colour


def grad(id, coords, stops, units='userSpaceOnUse'):
    return (f'<linearGradient id="{id}" {coords} gradientUnits="{units}" spreadMethod="reflect">'
            + ''.join(f'<stop offset="{o}" stop-color="{RAMP[i]}"/>' for o, i in stops) + '</linearGradient>')


# m: a diagonal sheen for text, dots and line art. bar: a polished rod, for the graphs.
SHEEN = grad('m', 'x1="0" y1="0" x2="26" y2="20"', [(0, 3), (.45, 4), (.6, 5), (.7, 4), (1, 3)])
ROD = grad('bar', 'x1="0" y1="0" x2="1" y2="0"', [(0, 1), (.28, 3), (.42, 5), (.58, 4), (1, 1)], 'objectBoundingBox')

if __name__ == '__main__':
    r = [c[1:] for c in RAMP]
    print('snake=color_snake=' + FLAT + '&color_dots=#161b22,' + ','.join(RAMP[1:5]))
    print('snake_light=color_snake=' + RAMP[2])
    print(f'footer=0:{r[1]},7:{r[3]},12:{r[5]},18:{r[4]},32:{r[2]},55:{r[0]},100:0D1117')
