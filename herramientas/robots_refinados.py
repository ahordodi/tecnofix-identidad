def retro_refinado(api, theme='color', small=False):
    path, rr, circle, line = (api['path'], api['rr'], api['circle'], api['line'])
    t = api['THEMES'][theme]
    i, s, a = (t['ink'], t['shell'], t['accent'])
    p = []
    sw = 1.8 if not small else 2.05
    if t['mono']:
        p.append(path('M52.633 15.1L57.7 7.9Q58.8 6 61 6H71.8Q74.8 6 75.7 8.9L79 20.7', None, i, sw))
    else:
        p.append(path('M52 16L57.7 7.9Q58.8 6 61 6H71.8Q74.8 6 75.7 8.9L79 20.7Z', a, i, sw))
    left = path('M10.6 36C6.4 36 4.7 40 4.7 45.2C4.7 50.4 6.4 54.4 10.6 54.4Z', s, i, sw)
    left += path('M12.2 33H17.3V57.5H12.2Q9.4 57.5 9.4 54.6V35.9Q9.4 33 12.2 33Z', s, i, sw)
    if not small:
        left += line('M10.7 53.6H16.9', i, 0.75)
    p.append(left)
    p.append('<g transform="translate(100 0) scale(-1 1)">' + left + '</g>')
    p.append(path('M4.7 95.3C10.6 80.7 18 76.4 29.5 76.4H70.5C82 76.4 89.4 80.7 95.3 95.3Z', s, i, sw))
    band = 'M17.4 95.3C20 86.8 22.7 79.8 27.8 76.4H32.2C27.6 79.9 25 87.4 23.3 95.3Z'
    p.append(path(band, i))
    p.append('<g transform="translate(100 0) scale(-1 1)">' + path(band, i) + '</g>')
    p.append(path('M36.2 95.3L41 86.4Q41.8 84.9 44 84.9H56Q58.2 84.9 59 86.4L63.8 95.3Z', a, i, 1.25))
    p.append(rr(35.5, 66, 29, 6.2, 3.1, s, i, sw))
    p.append(rr(35.5, 71.4, 29, 6.2, 3.1, s, i, sw))
    p.append(path('M41 15.1H60C74 15.1 84 22.2 84 34.4V54.3C84 63.1 77.1 67 65.5 67H34.5C22.9 67 16 63.1 16 54.3V34.4C16 22.2 26 15.1 41 15.1Z', s, i, sw))
    if not small:
        p.append(line('M25 32.5V30.5C25 23.2 29 18.1 36.6 15.6 M75 32.5V30.5C75 23.2 71 18.1 63.4 15.6', i, 0.7))
    p.append(line('M26.8 54C22.2 53.2 20.1 50.3 20.1 45V41.3C20.1 35.5 23.3 32.7 29.1 32.2C41.2 31.2 58.8 31.2 70.9 32.2C76.7 32.7 79.9 35.5 79.9 41.3V45C79.9 50.3 77.8 53.2 73.2 54', i, 0.7 if not small else 0.95))
    visor = 'M29.4 36.2H70.6C75.7 36.2 77.8 39.1 77.8 43.1V46.4C77.8 51.2 75.7 53.2 70.6 53.2H29.4C24.3 53.2 22.2 51.2 22.2 46.4V43.1C22.2 39.1 24.3 36.2 29.4 36.2Z'
    eyes = api['rr_d'](36.5, 38.3, 5, 12.8, 2.5) + ' ' + api['rr_d'](58.5, 38.3, 5, 12.8, 2.5)
    p.append(path(visor + (' ' + eyes if t['mono'] else ''), i, fill_rule='evenodd'))
    if not t['mono']:
        p.append('<g id="ojos-sensores">' + path(eyes, s) + '</g>')
    if not small:
        for x, y in [(31.7, 26.5), (68.3, 26.5), (31.7, 58.3), (68.3, 58.3), (31.7, 83), (68.3, 83)]:
            p.append(circle(x, y, 1.4, s, i, 1.0))
    return '<g id="robot-R05">' + ''.join(p) + '</g>'
