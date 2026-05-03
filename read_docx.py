import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_text_from_docx(docx_path):
    try:
        doc = zipfile.ZipFile(docx_path)
        content = doc.read('word/document.xml')
        root = ET.fromstring(content)
        
        namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        text = []
        for node in root.findall('.//w:t', namespaces):
            if node.text:
                text.append(node.text)
        return '\n'.join(text)
    except Exception as e:
        return str(e)

print(extract_text_from_docx(sys.argv[1]))
