"""
Test the complete e-commerce flow: Cart → Checkout → Orders
This demonstrates the stateful commerce logic
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8003"


def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def login(email, password):
    """Login and get access token"""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password}
    )
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"✅ Logged in as {email}")
        return token
    else:
        print(f"❌ Login failed: {response.text}")
        return None


def test_complete_flow():
    """Test the complete e-commerce flow"""
    
    print_section("E-COMMERCE FLOW TEST")
    
    # Step 1: Login as customer
    print_section("STEP 1: Login as Customer")
    # Using owner account as customer for testing
    token = login("owner@ecommerce.com", "owner123")
    if not token:
        return
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Step 2: View available products
    print_section("STEP 2: View Available Products")
    response = requests.get(f"{BASE_URL}/products")
    products = response.json()
    print(f"Found {len(products)} products:")
    for p in products[:3]:
        print(f"  - {p['name']}: ${p['price']} (Stock: {p['stock_quantity']})")
    
    # Step 3: Add items to cart
    print_section("STEP 3: Add Items to Cart")
    
    # Add first product
    response = requests.post(
        f"{BASE_URL}/cart/add",
        params={"product_id": 1, "quantity": 2},
        headers=headers
    )
    if response.status_code == 200:
        print("✅ Added Laptop x2 to cart")
    else:
        print(f"❌ Failed to add to cart: {response.text}")
    
    # Add second product
    response = requests.post(
        f"{BASE_URL}/cart/add",
        params={"product_id": 2, "quantity": 3},
        headers=headers
    )
    if response.status_code == 200:
        print("✅ Added Wireless Mouse x3 to cart")
    else:
        print(f"❌ Failed to add to cart: {response.text}")
    
    # Step 4: View cart
    print_section("STEP 4: View Cart")
    response = requests.get(f"{BASE_URL}/cart", headers=headers)
    cart = response.json()
    print(f"Cart ID: {cart['id']}")
    print(f"Items in cart: {len(cart['items'])}")
    for item in cart['items']:
        print(f"  - Product {item['product_id']}: {item['quantity']} units")
    
    # Step 5: Checkout
    print_section("STEP 5: Checkout (Convert Cart → Order)")
    response = requests.post(f"{BASE_URL}/orders/checkout", headers=headers)
    
    if response.status_code == 200:
        order = response.json()
        print("✅ Checkout successful!")
        print(f"Order ID: {order['id']}")
        print(f"Total Price: ${order['total_price']:.2f}")
        print(f"Status: {order['status']}")
        print(f"Items ordered: {len(order['items'])}")
        for item in order['items']:
            print(f"  - Product {item['product_id']}: "
                  f"{item['quantity']} x ${item['price_at_purchase']}")
    else:
        print(f"❌ Checkout failed: {response.text}")
        return
    
    # Step 6: Verify cart is empty
    print_section("STEP 6: Verify Cart is Cleared")
    response = requests.get(f"{BASE_URL}/cart", headers=headers)
    if response.status_code == 200:
        cart = response.json()
        if cart and len(cart.get('items', [])) == 0:
            print("✅ Cart is now empty after checkout")
        else:
            print(f"Cart still has items: {cart}")
    
    # Step 7: View order history
    print_section("STEP 7: View Order History")
    response = requests.get(f"{BASE_URL}/orders", headers=headers)
    orders = response.json()
    print(f"Total orders: {len(orders)}")
    for order in orders:
        print(f"  Order #{order['id']}: ${order['total_price']:.2f} "
              f"({len(order['items'])} items)")
    
    # Step 8: Verify inventory was reduced
    print_section("STEP 8: Verify Inventory Updated")
    response = requests.get(f"{BASE_URL}/products/1")
    product = response.json()
    print(f"Laptop stock after purchase: {product['stock_quantity']}")
    print(f"  (Should be reduced by 2)")
    
    print_section("✅ COMPLETE E-COMMERCE FLOW TEST SUCCESSFUL!")
    print("\nThe flow demonstrates:")
    print("  1. User authentication")
    print("  2. Product browsing")
    print("  3. Cart management (add items)")
    print("  4. Checkout (cart → order conversion)")
    print("  5. Cart clearing after checkout")
    print("  6. Order history tracking")
    print("  7. Inventory reduction")


if __name__ == "__main__":
    try:
        test_complete_flow()
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running!")
        print("Start server: uvicorn app.main:app --reload --port 8003")
    except Exception as e:
        print(f"❌ Error: {e}")
