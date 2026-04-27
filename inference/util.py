import markdown

def md_to_html(md):
    html = markdown.markdown(md)
    return html