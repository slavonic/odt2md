import lxml.etree as et
from odt2md.block import locate_blocks


def test_section():
    xml = et.fromstring(b'''<office:text xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"
        xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0">
        <text:p>a</text:p>
        <text:section text:name="S1"><text:h>b</text:h><text:section><text:p>c</text:p></text:section></text:section>
        <text:p>d</text:p>
    </office:text>''')
    assert [e.text for e in locate_blocks(xml)] == ['a', 'b', 'c', 'd']
