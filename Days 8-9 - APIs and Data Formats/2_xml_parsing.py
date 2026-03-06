"""
XML Parsing in Python
=====================
XML (eXtensible Markup Language) is used for structured data storage and exchange.
Python's xml.etree.ElementTree module provides tools to parse and create XML.

Key Concepts:
- Elements: XML tags (e.g., <product>)
- Attributes: Properties of elements (e.g., id="P001")
- Text: Content between tags
- Tree Structure: Hierarchical organization
"""

import xml.etree.ElementTree as ET
from pathlib import Path

def demonstrate_xml_parsing():
    """Parse XML file and extract data"""
    print("=" * 60)
    print("1. Parsing XML Files")
    print("=" * 60)

    xml_path = Path(__file__).parent / "sample_data" / "catalog.xml"

    try:
        # Parse XML file
        #ET is a module that provides functions and classes for working with XML data.
        tree = ET.parse(xml_path)
        root = tree.getroot() #getroot() method returns the root element of the XML tree, which is the top-level element in the XML document.

        print(f"Root element: {root.tag}")
        print(f"Root attributes: {root.attrib}")
        print()

        # Access store information
        store = root.find('store')
        if store is not None:
            print(f"Store Name: {store.get('name')}")
            print(f"Store Location: {store.get('location')}")
            print()

    except FileNotFoundError:
        print(f"Error: Could not find {xml_path}")
        print("Make sure the sample_data/catalog.xml file exists!")
        return
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return


def demonstrate_xml_iteration():
    """Iterate through XML elements"""
    print("=" * 60)
    print("2. Iterating Through XML Elements")
    print("=" * 60)

    xml_path = Path(__file__).parent / "sample_data" / "catalog.xml"

    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # Find all products
        products = root.findall('.//product')

        print(f"Total Products: {len(products)}\n")

        #difference between get and find:
        #get() is used to retrieve the value of an attribute from an XML element. 
        #It takes the name of the attribute as an argument and returns its value. If the attribute does not exist,
        #it returns None (or a default value if provided).
        #find() is used to search for a child element with a specific tag name. It returns the first matching element or None 
        #if no match is found. You can also use find() with an XPath-like expression to search for nested elements
        for product in products:
            # Get attributes
            product_id = product.get('id')

            # Get child elements
            name = product.find('name').text
            brand = product.find('brand').text
            price_elem = product.find('price')
            price = price_elem.text
            currency = price_elem.get('currency')
            stock = product.find('stock').text

            # Get categories (multiple elements)
            categories = [cat.text for cat in product.findall('.//category')]

            print(f"Product ID: {product_id}")
            print(f"  Name: {name}")
            print(f"  Brand: {brand}")
            print(f"  Price: {currency} {price}")
            print(f"  Stock: {stock} units")
            print(f"  Categories: {', '.join(categories)}")
            print()

    except Exception as e:
        print(f"Error: {e}")


def demonstrate_xml_search_methods():
    """Different methods to search XML"""
    print("=" * 60)
    print("3. XML Search Methods")
    print("=" * 60)

    xml_path = Path(__file__).parent / "sample_data" / "catalog.xml"

    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # Method 1: find() - finds first matching element
        print("Method 1: find() - First match")
        first_product = root.find('.//product')
        if first_product is not None:
            print(f"First Product: {first_product.find('name').text}")
        print()

        # Method 2: findall() - finds all matching elements
        print("Method 2: findall() - All matches")
        all_products = root.findall('.//product')
        print(f"Found {len(all_products)} products")
        print()

        # Method 3: iter() - iterate through all descendants
        print("Method 3: iter() - Iterate all prices")
        for price in root.iter('price'):
            print(f"  Price: {price.get('currency')} {price.text}")
        print()

        # Method 4: XPath-like expressions
        print("Method 4: XPath expressions")
        # Find products with specific attribute
        for product in root.findall(".//product[@id='P002']"):
            print(f"  Found product with ID P002: {product.find('name').text}")
        print()

    except Exception as e:
        print(f"Error: {e}")


def demonstrate_xml_creation():
    """Create XML from scratch"""
    print("=" * 60)
    print("4. Creating XML Programmatically")
    print("=" * 60)

    # Create root element
    inventory = ET.Element('inventory')
    inventory.set('last_updated', '2024-03-01')

    # Create warehouse element
    warehouse = ET.SubElement(inventory, 'warehouse')
    warehouse.set('id', 'WH001')
    warehouse.set('location', 'North')

    # Add items
    items_data = [
        {'sku': 'SKU001', 'name': 'Widget A', 'quantity': '100', 'price': '9.99'},
        {'sku': 'SKU002', 'name': 'Widget B', 'quantity': '75', 'price': '14.99'},
        {'sku': 'SKU003', 'name': 'Widget C', 'quantity': '50', 'price': '19.99'}
    ]

    for item_data in items_data:
        item = ET.SubElement(warehouse, 'item')
        item.set('sku', item_data['sku'])

        name = ET.SubElement(item, 'name')
        name.text = item_data['name']

        quantity = ET.SubElement(item, 'quantity')
        quantity.text = item_data['quantity']

        price = ET.SubElement(item, 'price')
        price.text = item_data['price']
        price.set('currency', 'USD')

    # Create tree and save to file
    tree = ET.ElementTree(inventory)
    output_path = Path(__file__).parent / "sample_data" / "inventory_output.xml"

    # Write with pretty formatting
    ET.indent(tree, space="  ")  # Python 3.9+
    tree.write(output_path, encoding='utf-8', xml_declaration=True)

    print(f"Created XML file: {output_path}")
    print("\nGenerated XML content:")
    print(ET.tostring(inventory, encoding='unicode'))
    print()


def demonstrate_xml_modification():
    """Modify existing XML"""
    print("=" * 60)
    print("5. Modifying XML Data")
    print("=" * 60)

    xml_path = Path(__file__).parent / "sample_data" / "catalog.xml"

    try:
        # Parse existing XML
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # Modify product prices (apply 10% discount)
        for product in root.findall('.//product'):
            price_elem = product.find('price')
            current_price = float(price_elem.text)
            new_price = current_price * 0.9  # 10% discount
            price_elem.text = f"{new_price:.2f}"

            # Add a discount attribute
            product.set('discounted', 'true')

        # Add a new product
        products_elem = root.find('.//products')
        if products_elem is not None:
            new_product = ET.SubElement(products_elem, 'product')
            new_product.set('id', 'P004')

            name = ET.SubElement(new_product, 'name')
            name.text = 'Tablet'

            brand = ET.SubElement(new_product, 'brand')
            brand.text = 'TechBrand'

            price = ET.SubElement(new_product, 'price')
            price.text = '399.99'
            price.set('currency', 'USD')

            stock = ET.SubElement(new_product, 'stock')
            stock.text = '30'

        # Save modified XML
        output_path = Path(__file__).parent / "sample_data" / "catalog_modified.xml"
        ET.indent(tree, space="  ")
        tree.write(output_path, encoding='utf-8', xml_declaration=True)

        print(f"Modified XML saved to: {output_path}")
        print("Changes made:")
        print("  - Applied 10% discount to all products")
        print("  - Added 'discounted' attribute to products")
        print("  - Added new product (Tablet)")
        print()

    except Exception as e:
        print(f"Error: {e}")


def demonstrate_xml_from_string():
    """Parse XML from string (like API responses)"""
    print("=" * 60)
    print("6. Parsing XML from String")
    print("=" * 60)

    # XML string (typically received from an API)
    xml_string = """<?xml version="1.0"?>
    <response>
        <status>success</status>
        <data>
            <users>
                <user id="1">
                    <username>alice123</username>
                    <email>alice@example.com</email>
                    <role>admin</role>
                </user>
                <user id="2">
                    <username>bob456</username>
                    <email>bob@example.com</email>
                    <role>user</role>
                </user>
            </users>
        </data>
    </response>
    """

    # Parse XML string
    root = ET.fromstring(xml_string)

    #why do we add .text after find() method?
    #The .text attribute is used to access the text content of an XML element. 
    #When you use the find() method to locate an element, it returns an Element object. 
    #To get the actual text content inside that element, you need to access the .text attribute of the Element object.
    
    # Extract data
    status = root.find('status').text
    print(f"Response Status: {status}\n")

    print("Users:")
    for user in root.findall('.//user'):
        user_id = user.get('id')
        username = user.find('username').text
        email = user.find('email').text
        role = user.find('role').text

        print(f"  User {user_id}: {username}")
        print(f"    Email: {email}")
        print(f"    Role: {role}")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("XML Parsing Demonstration")
    print("=" * 60 + "\n")

    demonstrate_xml_parsing()
    demonstrate_xml_iteration()
    demonstrate_xml_search_methods()
    demonstrate_xml_creation()
    demonstrate_xml_modification()
    demonstrate_xml_from_string()

    print("=" * 60)
    print("XML Parsing Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
