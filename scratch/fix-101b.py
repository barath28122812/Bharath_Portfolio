path = r'src/Components/About.tsx'
text = open(path, encoding='utf-8').read()
old = """<span style={{ "display": 'block', "textAlign": 'center', "color": 'var(--token-e354a3cd-fc10-4572-8441-4fe955f17d9e, rgb(0, 0, 0))', "width": '100%', "fontFamily": '"Inter", sans-serif', "fontSize": '25px', "fontStyle": 'normal', "fontWeight": '600', "letterSpacing": '0em', "lineHeight": '1.1em' } as FramerStyle}><CountUp target={101} suffix="%" /></span>"""
new = """<span aria-hidden="true" style={{ "display": 'block', "textAlign": 'center', "color": 'var(--token-e354a3cd-fc10-4572-8441-4fe955f17d9e, rgb(0, 0, 0))', "width": '100%', "fontFamily": '"Inter", sans-serif', "fontSize": '25px', "fontStyle": 'normal', "fontWeight": '600', "letterSpacing": '0em', "lineHeight": '1.1em' } as FramerStyle}>{"\\u00A0"}</span>"""
print('found:', old in text)
text = text.replace(old, new)
open(path, 'w', encoding='utf-8', newline='').write(text)
print('remaining 101:', 'target={101}' in text)
