path = r'src/Components/About.tsx'
text = open(path, encoding='utf-8').read()
old = """<span style={{ "display": 'block', "textAlign": 'center', "color": 'var(--token-e354a3cd-fc10-4572-8441-4fe955f17d9e, rgb(0, 0, 0))', "width": '100%', "fontFamily": '"Inter", sans-serif', "fontSize": '35px', "fontStyle": 'normal', "fontWeight": '600', "letterSpacing": '0em', "lineHeight": '1.1em' } as FramerStyle}><CountUp target={101} suffix="%" /></span>"""
new = """<span aria-hidden="true" style={{ "display": 'block', "textAlign": 'center', "color": 'var(--token-e354a3cd-fc10-4572-8441-4fe955f17d9e, rgb(0, 0, 0))', "width": '100%', "fontFamily": '"Inter", sans-serif', "fontSize": '35px', "fontStyle": 'normal', "fontWeight": '600', "letterSpacing": '0em', "lineHeight": '1.1em' } as FramerStyle}>{"\\u00A0"}</span>"""
count = text.count(old)
print('35px count:', count)
text = text.replace(old, new)
old2 = old.replace("'fontSize': '35px'", "'fontSize': '25px'")
new2 = new.replace("'fontSize': '35px'", "'fontSize': '25px'")
count2 = text.count(old2)
print('25px count:', count2)
text = text.replace(old2, new2)
open(path, 'w', encoding='utf-8', newline='').write(text)
print('remaining 101:', 'target={101}' in text)
