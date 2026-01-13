import markdown
from xhtml2pdf import pisa
import os

def convert_md_to_pdf(source_md, output_pdf):
    # 1. Read Markdown file
    with open(source_md, 'r', encoding='utf-8') as f:
        text = f.read()

    # 2. Convert Markdown to HTML
    html_text = markdown.markdown(text, extensions=['extra', 'codehilite'])

    # 3. Add styling (CSS)
    # Using a simple CSS for better PDF readability
    full_html = f"""
    <html>
    <head>
    <style>
        body {{
            font-family: Helvetica, sans-serif;
            font-size: 12pt;
            line-height: 1.5;
            margin: 40px;
        }}
        h1, h2, h3 {{
            color: #2c3e50;
            border-bottom: 1px solid #eee;
            padding-bottom: 10px;
        }}
        pre {{
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            padding: 10px;
            font-family: monospace;
            white-space: pre-wrap;
        }}
        code {{
            background-color: #f8f9fa;
            padding: 2px 4px;
            font-family: monospace;
        }}
        li {{
            margin-bottom: 5px;
        }}
    </style>
    </head>
    <body>
    {html_text}
    </body>
    </html>
    """

    # 4. Convert HTML to PDF
    with open(output_pdf, "wb") as result_file:
        pisa_status = pisa.CreatePDF(
            full_html,                # the HTML to convert
            dest=result_file          # file handle to recieve result
        )

    if pisa_status.err:
        print(f"Error converting to PDF: {pisa_status.err}")
    else:
        print(f"Successfully created PDF: {output_pdf}")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    md_file = os.path.join(base_dir, "project_documentation.md")
    pdf_file = os.path.join(base_dir, "Project_Documentation.pdf")
    
    if os.path.exists(md_file):
        convert_md_to_pdf(md_file, pdf_file)
    else:
        print(f"File not found: {md_file}")
