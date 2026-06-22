import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# 1. Page Configuration
st.set_page_config(
    page_title="ShopNova",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_URL = "http://localhost:8001"

# 2. Session State Initialization
if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None
if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "current_page" not in st.session_state:
    st.session_state.current_page = "Home"
if "selected_product_id" not in st.session_state:
    st.session_state.selected_product_id = None
if "edit_category_id" not in st.session_state:
    st.session_state.edit_category_id = None
if "edit_product_id" not in st.session_state:
    st.session_state.edit_product_id = None
if "checkout_active" not in st.session_state:
    st.session_state.checkout_active = False

IS_DARK = st.session_state.theme == "dark"

# 3. Theme Toggle Pattern
def toggle_theme():
    st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"

# 4. CSS Design System
# Color variables and global overrides
BG_COLOR = "#09090b" if IS_DARK else "#ffffff"
CARD_BG = "#0f0f13" if IS_DARK else "#fcfcfd"
BORDER_COLOR = "#1e1e24" if IS_DARK else "#e4e4e7"
TEXT_COLOR = "#fafafa" if IS_DARK else "#09090b"
TEXT_MUTED = "#8e9196" if IS_DARK else "#71717a"
ACCENT_COLOR = "#3d5eff"

CSS_STYLES = f"""
<style>
/* Hide standard Streamlit chrome */
header[data-testid="stHeader"], #MainMenu, footer, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], .stDeployButton,
div[data-testid="stSidebarCollapsedControl"] {{
    display: none !important;
}}

/* Global app overrides */
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main, .block-container, section[data-testid="stMain"] {{
    background-color: {BG_COLOR} !important;
    color: {TEXT_COLOR} !important;
    font-family: 'DM Sans', -apple-system, sans-serif !important;
}}
.block-container {{
    padding: 1.5rem 2.5rem 3rem !important;
    max-width: 1360px !important;
}}

/* Custom Cards */
.custom-card {{
    background: {CARD_BG};
    border: 1px solid {BORDER_COLOR};
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: { "none" if IS_DARK else "0 4px 20px -2px rgba(0,0,0,0.05)" };
    margin-bottom: 1.25rem;
}}
.custom-card:hover {{
    border-color: {ACCENT_COLOR}50;
}}

/* Metric styling */
.metric-title {{
    font-size: 0.85rem;
    color: {TEXT_MUTED};
    font-weight: 500;
    margin-bottom: 0.25rem;
}}
.metric-value {{
    font-size: 2rem;
    font-weight: 800;
    color: {TEXT_COLOR};
    letter-spacing: -0.03em;
}}

/* Hero Section */
.hero-gradient {{
    background: linear-gradient(135deg, #1e1b4b 0%, #0f0c29 50%, #03001e 100%) !important;
    color: white !important;
    border: 1px solid #3d5eff20;
    border-radius: 24px;
    padding: 3.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}}

/* Badges */
.status-badge {{
    display: inline-block;
    padding: 4px 10px;
    border-radius: 9999px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: capitalize;
}}
.badge-pending {{ color: #fbbf24; background: rgba(251,191,36,0.12); border: 1px solid rgba(251,191,36,0.2); }}
.badge-confirmed {{ color: #60a5fa; background: rgba(96,165,250,0.12); border: 1px solid rgba(96,165,250,0.2); }}
.badge-processing {{ color: #c084fc; background: rgba(192,132,252,0.12); border: 1px solid rgba(192,132,252,0.2); }}
.badge-shipped {{ color: #22d3ee; background: rgba(34,211,238,0.12); border: 1px solid rgba(34,211,238,0.2); }}
.badge-delivered {{ color: #34d399; background: rgba(52,211,153,0.12); border: 1px solid rgba(52,211,153,0.2); }}
.badge-cancelled {{ color: #f87171; background: rgba(248,113,113,0.12); border: 1px solid rgba(248,113,113,0.2); }}

/* Data Table custom styling */
.data-table {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 0.85rem;
}}
.data-table th {{
    text-align: left;
    padding: 0.75rem 1rem;
    color: {TEXT_MUTED};
    font-weight: 600;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    border-bottom: 1px solid {BORDER_COLOR};
}}
.data-table td {{
    padding: 0.85rem 1rem;
    color: {TEXT_COLOR};
    border-bottom: 1px solid {BORDER_COLOR}50;
    vertical-align: middle;
}}
.data-table tr:last-child td {{
    border-bottom: none;
}}

/* Forms */
div[data-testid="stForm"] {{
    background: {CARD_BG} !important;
    border: 1px solid {BORDER_COLOR} !important;
    border-radius: 16px !important;
    padding: 1.5rem !important;
}}

/* Custom buttons / elements */
.btn-accent {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: {ACCENT_COLOR};
    color: white !important;
    font-weight: 600;
    padding: 0.5rem 1rem;
    border-radius: 8px;
    text-decoration: none;
    border: none;
    cursor: pointer;
}}
</style>
"""
st.markdown(CSS_STYLES, unsafe_allow_html=True)

# Plotly styling reference
PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans, sans-serif", color="#71717a" if not IS_DARK else "#a1a1aa", size=11),
    margin=dict(l=0, r=0, t=10, b=0),
    xaxis=dict(
        gridcolor="rgba(0,0,0,0.04)" if not IS_DARK else "rgba(255,255,255,0.04)",
        zerolinecolor="rgba(0,0,0,0.04)" if not IS_DARK else "rgba(255,255,255,0.04)",
        tickfont=dict(size=10, color="#8e9196"),
    ),
    yaxis=dict(
        gridcolor="rgba(0,0,0,0.04)" if not IS_DARK else "rgba(255,255,255,0.04)",
        zerolinecolor="rgba(0,0,0,0.04)" if not IS_DARK else "rgba(255,255,255,0.04)",
        tickfont=dict(size=10, color="#8e9196"),
    ),
)

# 5. Core API Helper
def api_request(method, path, data=None, params=None):
    url = f"{BASE_URL}{path}"
    headers = {
        "Content-Type": "application/json"
    }
    if st.session_state.token:
        headers["Authorization"] = f"Bearer {st.session_state.token}"
        
    try:
        if method.upper() == "GET":
            r = requests.get(url, headers=headers, params=params)
        elif method.upper() == "POST":
            r = requests.post(url, headers=headers, json=data, params=params)
        elif method.upper() == "PUT":
            r = requests.put(url, headers=headers, json=data, params=params)
        elif method.upper() == "DELETE":
            r = requests.delete(url, headers=headers, json=data, params=params)
            
        if r.status_code in [200, 201]:
            return r.json()
        elif r.status_code == 204:
            return True
        elif r.status_code == 401:
            st.session_state.token = None
            st.session_state.user = None
            st.toast("Session expired. Please sign in again.")
            st.rerun()
        else:
            try:
                err = r.json().get("detail", "Request failed")
            except:
                err = r.text
            st.error(f"Error: {err}")
            return None
    except Exception as e:
        st.error(f"Connection failed: {e}")
        return None

# 6. Helper widgets
def render_badge(status):
    return f'<span class="status-badge badge-{status}">{status}</span>'

# 7. Navigation Tabs
isAdmin = st.session_state.user and st.session_state.user.get("role") == "admin"
isLoggedIn = st.session_state.token is not None

# Set up header columns
head_left, head_middle, head_right = st.columns([5, 4, 3])

with head_left:
    st.markdown("""
    <div style='display: flex; align-items: center; gap: 10px; margin-top: 5px;'>
        <div style='width: 32px; height: 32px; background: linear-gradient(135deg, #3d5eff, #ac5eff); border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;'>S</div>
        <span style='font-size: 1.5rem; font-weight: 800; background: linear-gradient(to right, #3d5eff, #ac5eff); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>ShopNova</span>
    </div>
    """, unsafe_allow_html=True)

with head_middle:
    # Navigation controls inside header
    pages = ["Home", "Products"]
    if isLoggedIn:
        if isAdmin:
            pages += ["Admin Panel"]
        else:
            pages += ["Cart", "My Orders"]
    else:
        pages += ["Sign In", "Register"]
        
    cols = st.columns(len(pages))
    for i, p in enumerate(pages):
        # Render clean menu options
        is_selected = st.session_state.current_page == p
        style = "background-color: #3d5eff20; border-color: #3d5eff; color: white;" if is_selected else "color: #8e9196; border-color: transparent;"
        if cols[i].button(p, key=f"nav_btn_{p}", use_container_width=True, help=f"Go to {p}"):
            st.session_state.current_page = p
            st.session_state.selected_product_id = None
            st.session_state.checkout_active = False
            st.rerun()

with head_right:
    # Theme toggle & Sign out
    theme_cols = st.columns([2, 1]) if isLoggedIn else st.columns([1])
    with theme_cols[0]:
        theme_label = "☀️ Light Theme" if IS_DARK else "🌙 Dark Theme"
        st.button(theme_label, on_click=toggle_theme, use_container_width=True, key="theme_toggle")
    if isLoggedIn:
        with theme_cols[1]:
            if st.button("Logout", key="logout_btn", use_container_width=True):
                st.session_state.token = None
                st.session_state.user = None
                st.session_state.current_page = "Home"
                st.toast("Signed out successfully!")
                st.rerun()

st.markdown("<hr style='margin: 0.5rem 0 1.5rem 0; border: 0; border-top: 1px solid " + BORDER_COLOR + "50;'>", unsafe_allow_html=True)

# 8. View Handlers

# HOME PAGE
def view_home():
    # Hero section
    st.markdown("""
    <div class="hero-gradient">
        <div style="max-width: 650px; position: relative; z-index: 2;">
            <div style="display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px; background: rgba(61,94,255,0.15); border: 1px solid rgba(61,94,255,0.25); border-radius: 999px; font-size: 0.8rem; font-weight: 600; color: #6088ff; margin-bottom: 1.5rem;">
                ⚡ Shop the Future of Retail
            </div>
            <h1 style="font-size: 3rem; font-weight: 900; line-height: 1.1; margin-bottom: 1rem; color: white;">ShopNova Smart E-Commerce</h1>
            <p style="font-size: 1rem; color: #a1a1aa; line-height: 1.5; margin-bottom: 2rem;">
                Explore thousands of premium products, secure checkouts, order timelines, 
                and a lightning-fast responsive interface.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Showcase categories
    categories = api_request("GET", "/api/categories")
    if categories:
        st.subheader("Shop by Category")
        cols = st.columns(min(len(categories), 5))
        for idx, cat in enumerate(categories):
            col = cols[idx % 5]
            with col:
                st.markdown(f"""
                <div class="custom-card" style="text-align: center; cursor: pointer; padding: 1.25rem;">
                    <h3 style="margin: 0; font-size: 1rem; font-weight: 700;">{cat['name']}</h3>
                    <p style="font-size: 0.75rem; color: {TEXT_MUTED}; margin: 5px 0 0 0; min-height: 35px; line-clamp: 2;">{cat['description'] or ''}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Explore", key=f"cat_exp_{cat['id']}", use_container_width=True):
                    st.session_state.current_page = "Products"
                    st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Featured Products
    st.subheader("Featured Products")
    prod_data = api_request("GET", "/api/products", params={"page_size": 4, "sort_by": "newest"})
    if prod_data and "products" in prod_data:
        cols = st.columns(4)
        for idx, prod in enumerate(prod_data["products"]):
            col = cols[idx % 4]
            with col:
                st.markdown(f"""
                <div class="custom-card">
                    <img src="{prod['image_url'] or 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400'}" style="width: 100%; height: 180px; object-fit: cover; border-radius: 10px; margin-bottom: 1rem;">
                    <div style="font-size: 0.75rem; color: {TEXT_MUTED}; font-weight: 600; text-transform: uppercase;">{prod.get('category', {}).get('name', 'General')}</div>
                    <h4 style="margin: 5px 0; font-size: 1.05rem; font-weight: 700; line-clamp: 1;">{prod['name']}</h4>
                    <div style="font-size: 1.25rem; font-weight: 800; color: {TEXT_COLOR}; margin-top: 10px;">${prod['price']:.2f}</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button("View Product Details", key=f"view_feat_{prod['id']}", use_container_width=True):
                    st.session_state.selected_product_id = prod["id"]
                    st.session_state.current_page = "Products"
                    st.rerun()

# PRODUCT CATALOG
def view_catalog():
    if st.session_state.selected_product_id:
        view_product_detail(st.session_state.selected_product_id)
        return

    # Filter sidebar (rendered inside main container using columns)
    filter_col, grid_col = st.columns([1, 3])
    
    with filter_col:
        st.markdown(f'<div class="custom-card">', unsafe_allow_html=True)
        st.markdown("### Search & Filters")
        search = st.text_input("Search Products", placeholder="Search...")
        
        categories = api_request("GET", "/api/categories")
        cat_options = ["All Categories"]
        cat_map = {}
        if categories:
            for c in categories:
                cat_options.append(c["name"])
                cat_map[c["name"]] = c["id"]
        selected_cat = st.selectbox("Category", cat_options)
        
        min_price = st.number_input("Min Price", min_value=0.0, step=5.0)
        max_price = st.number_input("Max Price", min_value=0.0, step=5.0, value=0.0)
        
        sort_by = st.selectbox("Sort By", ["Newest", "Price: Low to High", "Price: High to Low"])
        st.markdown('</div>', unsafe_allow_html=True)
        
    with grid_col:
        # Build API query
        params = {"page_size": 12}
        if search:
            params["search"] = search
        if selected_cat != "All Categories":
            params["category_id"] = cat_map[selected_cat]
        if min_price > 0:
            params["min_price"] = min_price
        if max_price > 0:
            params["max_price"] = max_price
            
        sort_mapping = {"Newest": "newest", "Price: Low to High": "price_asc", "Price: High to Low": "price_desc"}
        params["sort_by"] = sort_mapping[sort_by]
        
        prod_data = api_request("GET", "/api/products", params=params)
        
        if prod_data and "products" in prod_data:
            products = prod_data["products"]
            st.markdown(f"**Found {prod_data['total']} products**")
            
            if len(products) == 0:
                st.info("No products found matching the criteria.")
            else:
                # 3-column layout
                cols = st.columns(3)
                for idx, prod in enumerate(products):
                    col = cols[idx % 3]
                    with col:
                        st.markdown(f"""
                        <div class="custom-card">
                            <img src="{prod['image_url'] or 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400'}" style="width: 100%; height: 160px; object-fit: cover; border-radius: 10px; margin-bottom: 0.75rem;">
                            <div style="font-size: 0.72rem; color: {TEXT_MUTED}; font-weight: 600; text-transform: uppercase;">{prod.get('category', {}).get('name', 'General')}</div>
                            <h4 style="margin: 4px 0; font-size: 0.95rem; font-weight: 700; line-clamp: 1;">{prod['name']}</h4>
                            <div style="font-size: 1.1rem; font-weight: 800; color: {TEXT_COLOR}; margin-top: 8px;">${prod['price']:.2f}</div>
                        </div>
                        """, unsafe_allow_html=True)
                        if st.button("View Product Details", key=f"view_prod_{prod['id']}", use_container_width=True):
                            st.session_state.selected_product_id = prod["id"]
                            st.rerun()
        else:
            st.error("Failed to load products.")

# PRODUCT DETAIL VIEW
def view_product_detail(product_id):
    st.button("← Back to Products", key="back_to_catalog", on_click=lambda: setattr(st.session_state, "selected_product_id", None))
    
    prod = api_request("GET", f"/api/products/{product_id}")
    if not prod:
        st.error("Product not found.")
        return
        
    col1, col2 = st.columns(2)
    
    with col1:
        st.image(prod["image_url"] or "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800", use_container_width=True)
        
    with col2:
        category_name = prod.get("category", {}).get("name", "General") if prod.get("category") else "General"
        st.caption(f"🏷️ {category_name}")
        st.title(prod["name"])
        st.markdown(f"<h2 style='font-weight: 800; margin-top: 0;'>${prod['price']:.2f}</h2>", unsafe_allow_html=True)
        
        # Stock badge
        stock = prod["stock"]
        if stock > 0:
            st.markdown('<span class="status-badge badge-delivered">In Stock</span>', unsafe_allow_html=True)
            st.caption(f"Remaining: {stock} units")
        else:
            st.markdown('<span class="status-badge badge-cancelled">Out of Stock</span>', unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.write(prod["description"] or "No description available.")
        st.markdown("<hr style='margin: 1.5rem 0; border: 0; border-top: 1px solid " + BORDER_COLOR + "50;'>", unsafe_allow_html=True)
        
        if stock > 0:
            quantity = st.number_input("Quantity", min_value=1, max_value=stock, value=1)
            
            if st.button("Add to Cart 🛒", key="add_to_cart_btn", type="primary", use_container_width=True):
                if not isLoggedIn:
                    st.error("You must be logged in to add products to your cart.")
                    st.session_state.current_page = "Sign In"
                    st.rerun()
                
                payload = {"product_id": product_id, "quantity": quantity}
                res = api_request("POST", "/api/cart/add", data=payload)
                if res:
                    st.toast("Added to cart!")
                    st.session_state.selected_product_id = None
                    st.session_state.current_page = "Cart"
                    st.rerun()
        else:
            st.button("Out of Stock", disabled=True, use_container_width=True)

# SHOPPING CART
def view_cart():
    if st.session_state.checkout_active:
        view_checkout()
        return

    st.subheader("Your Cart")
    cart_data = api_request("GET", "/api/cart")
    
    if not cart_data or len(cart_data["items"]) == 0:
        st.info("Your shopping cart is empty.")
        if st.button("Browse Products", key="browse_from_cart"):
            st.session_state.current_page = "Products"
            st.rerun()
        return
        
    items_col, summary_col = st.columns([2, 1])
    
    with items_col:
        for idx, item in enumerate(cart_data["items"]):
            prod = item["product"]
            if not prod:
                continue
            
            # Clean layout for cart items
            st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; gap: 15px; align-items: center;">
                    <img src="{prod['image_url'] or 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=100'}" style="width: 80px; height: 80px; object-fit: cover; border-radius: 8px;">
                    <div style="flex: 1;">
                        <h4 style="margin: 0; font-size: 1.1rem; font-weight: 700;">{prod['name']}</h4>
                        <p style="margin: 5px 0; color: {TEXT_MUTED}; font-size: 0.85rem;">Price: ${prod['price']:.2f}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Controls column for modifications
            c1, c2, c3 = st.columns([1, 1, 2])
            with c1:
                qty = st.number_input("Qty", min_value=1, max_value=prod["stock"], value=item["quantity"], key=f"qty_input_{item['id']}")
                if qty != item["quantity"]:
                    api_request("PUT", "/api/cart/update", data={"cart_item_id": item["id"], "quantity": qty})
                    st.rerun()
            with c2:
                if st.button("Remove 🗑️", key=f"remove_item_{item['id']}", use_container_width=True):
                    api_request("DELETE", "/api/cart/remove", data={"cart_item_id": item["id"]})
                    st.toast("Item removed!")
                    st.rerun()
                    
    with summary_col:
        st.markdown(f'<div class="custom-card">', unsafe_allow_html=True)
        st.markdown("### Order Summary")
        
        subtotal = cart_data["total_amount"]
        shipping = 0.0 if subtotal >= 50.0 else 5.99
        total = subtotal + shipping
        
        st.write(f"Subtotal ({cart_data['total_items']} items): `${subtotal:.2f}`")
        st.write(f"Shipping: `{'Free' if shipping == 0 else f'${shipping:.2f}'}`")
        if shipping > 0:
            st.caption(f"Add `${(50.0 - subtotal):.2f}` more for Free Shipping!")
            
        st.markdown(f"<h3 style='margin-bottom: 1.5rem;'>Total: ${total:.2f}</h3>", unsafe_allow_html=True)
        
        if st.button("Proceed to Checkout", key="checkout_proceed_btn", type="primary", use_container_width=True):
            st.session_state.checkout_active = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# CHECKOUT PAGE
def view_checkout():
    st.button("← Back to Cart", key="back_to_cart", on_click=lambda: setattr(st.session_state, "checkout_active", False))
    
    st.subheader("Checkout details")
    
    cart_data = api_request("GET", "/api/cart")
    if not cart_data or len(cart_data["items"]) == 0:
        st.session_state.checkout_active = False
        st.rerun()
        
    form_col, summary_col = st.columns([2, 1])
    
    with form_col:
        with st.form("shipping_address_form"):
            street = st.text_input("Street Address *", placeholder="123 Main St")
            city = st.text_input("City *", placeholder="Austin")
            state = st.text_input("State *", placeholder="TX")
            zipcode = st.text_input("ZIP Code *", placeholder="78701")
            country = st.text_input("Country *", value="US")
            
            st.info("🔒 This is a demo application. No real payment will be processed.")
            
            submitted = st.form_submit_button("Place Order", use_container_width=True)
            if submitted:
                if not (street and city and state and zipcode and country):
                    st.error("Please fill in all address fields.")
                else:
                    shippingAddress = f"{street}, {city}, {state} {zipcode}, {country}"
                    res = api_request("POST", "/api/orders", data={"shipping_address": shippingAddress})
                    if res:
                        st.toast("Order placed successfully!")
                        st.session_state.checkout_active = False
                        st.session_state.current_page = "My Orders"
                        st.rerun()
                        
    with summary_col:
        st.markdown(f'<div class="custom-card">', unsafe_allow_html=True)
        st.markdown("### Cart Items")
        for item in cart_data["items"]:
            prod = item["product"]
            st.write(f"**{prod['name']}** × {item['quantity']} — `${(prod['price'] * item['quantity']):.2f}`")
            
        subtotal = cart_data["total_amount"]
        shipping = 0.0 if subtotal >= 50.0 else 5.99
        total = subtotal + shipping
        st.markdown("<hr style='margin: 10px 0;'>", unsafe_allow_html=True)
        st.write(f"Subtotal: `${subtotal:.2f}`")
        st.write(f"Shipping: `${shipping:.2f}`")
        st.markdown(f"#### Total: ${total:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)

# MY ORDERS
def view_orders():
    st.subheader("My Orders")
    orders_data = api_request("GET", "/api/orders")
    
    if not orders_data or len(orders_data["orders"]) == 0:
        st.info("You haven't placed any orders yet.")
        return
        
    for o in orders_data["orders"]:
        # Collapsible box for each order
        order_date = datetime.fromisoformat(o["order_date"].replace("Z", "")).strftime("%b %d, %Y")
        label = f"📦 {o['order_number']} — Placed on {order_date} — Total: ${o['total_amount']:.2f}"
        
        with st.expander(label):
            st.markdown(f"**Shipping Address**: {o['shipping_address']}")
            st.markdown(f"**Status**: {render_badge(o['status'])}", unsafe_allow_html=True)
            
            # Tracking timeline
            steps = ["pending", "confirmed", "processing", "shipped", "delivered"]
            if o["status"] != "cancelled":
                try:
                    curr_step = steps.index(o["status"])
                except:
                    curr_step = 0
                timeline_html = "<div style='display: flex; justify-content: space-between; align-items: center; margin: 1.5rem 0;'>"
                for idx, step in enumerate(steps):
                    active_style = "background: #3d5eff; color: white;" if idx <= curr_step else "background: #27272a; color: #71717a;"
                    timeline_html += f"""
                    <div style='text-align: center; flex: 1;'>
                        <div style='width: 24px; height: 24px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: bold; {active_style}'>{idx+1}</div>
                        <div style='font-size: 0.7rem; margin-top: 5px; text-transform: capitalize; color: {"#3d5eff" if idx <= curr_step else "#71717a"}'>{step}</div>
                    </div>
                    """
                    if idx < len(steps) - 1:
                        line_color = "#3d5eff" if idx < curr_step else "#27272a"
                        timeline_html += f"<div style='flex: 2; height: 2px; background: {line_color}; margin-bottom: 20px;'></div>"
                timeline_html += "</div>"
                st.markdown(timeline_html, unsafe_allow_html=True)
                
            st.markdown("**Order Line Items**")
            rows = ""
            for item in o["items"]:
                prod = item["product"]
                prod_name = prod["name"] if prod else "Deleted Product"
                rows += f"<tr><td>{prod_name}</td><td>${item['price']:.2f}</td><td>{item['quantity']}</td><td>${(item['price'] * item['quantity']):.2f}</td></tr>"
            
            st.markdown(f"""
            <table class="data-table">
                <thead><tr><th>Product Name</th><th>Price</th><th>Qty</th><th>Subtotal</th></tr></thead>
                <tbody>{rows}</tbody>
            </table>
            """, unsafe_allow_html=True)

# ADMIN PANEL
def view_admin():
    st.subheader("Admin Control Panel")
    
    admin_tab = st.selectbox("Dashboard Section", ["Analytics & Stats", "Categories CRUD", "Products CRUD", "Order Pipeline", "Users Management"])
    
    if admin_tab == "Analytics & Stats":
        view_admin_analytics()
    elif admin_tab == "Categories CRUD":
        view_admin_categories()
    elif admin_tab == "Products CRUD":
        view_admin_products()
    elif admin_tab == "Order Pipeline":
        view_admin_orders()
    elif admin_tab == "Users Management":
        view_admin_users()

def view_admin_analytics():
    stats = api_request("GET", "/api/admin/dashboard")
    if not stats:
        st.error("Failed to load dashboard statistics.")
        return
        
    # KPI Grid
    kpi_cols = st.columns(4)
    with kpi_cols[0]:
        st.markdown(f"""
        <div class="custom-card">
            <div class="metric-title">Total Revenue</div>
            <div class="metric-value">${stats['total_revenue']:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    with kpi_cols[1]:
        st.markdown(f"""
        <div class="custom-card">
            <div class="metric-title">Total Orders</div>
            <div class="metric-value">{stats['total_orders']}</div>
        </div>
        """, unsafe_allow_html=True)
    with kpi_cols[2]:
        st.markdown(f"""
        <div class="custom-card">
            <div class="metric-title">Active Products</div>
            <div class="metric-value">{stats['total_products']}</div>
        </div>
        """, unsafe_allow_html=True)
    with kpi_cols[3]:
        st.markdown(f"""
        <div class="custom-card">
            <div class="metric-title">Active Customers</div>
            <div class="metric-value">{stats['total_users']}</div>
        </div>
        """, unsafe_allow_html=True)
        
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="chart-wrap">
            <div class="chart-title">Revenue Overview</div>
            <div class="chart-subtitle">Monthly sales aggregates</div>
        """, unsafe_allow_html=True)
        
        # Render a nice revenue Area chart
        chart_df = pd.DataFrame([
            {"month": "Jan", "revenue": 4200}, {"month": "Feb", "revenue": 5800},
            {"month": "Mar", "revenue": 4900}, {"month": "Apr", "revenue": 7200},
            {"month": "May", "revenue": 6800}, {"month": "Jun", "revenue": 9100},
        ])
        fig = px.area(chart_df, x="month", y="revenue")
        fig.update_traces(line_color="#3d5eff", fillcolor="rgba(61,94,255,0.2)")
        fig.update_layout(**PLOT_LAYOUT, height=240)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="chart-wrap">
            <div class="chart-title">Top Selling Products</div>
            <div class="chart-subtitle">By total quantity sold</div>
        """, unsafe_allow_html=True)
        
        top_prods = stats.get("top_products", [])
        if len(top_prods) == 0:
            st.write("No sales data available.")
        else:
            rows = ""
            for idx, p in enumerate(top_prods):
                rows += f"<tr><td><b>#{idx+1}</b> {p['name']}</td><td>{p['total_sold']} sold</td><td>${p['price']:.2f}</td></tr>"
            st.markdown(f'<table class="data-table"><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

def view_admin_categories():
    st.markdown("### Manage Product Categories")
    categories = api_request("GET", "/api/categories")
    
    create_col, list_col = st.columns([1, 2])
    
    with create_col:
        # Check if editing
        edit_id = st.session_state.edit_category_id
        action = "Update" if edit_id else "Create"
        st.markdown(f"#### {action} Category")
        
        form_name = ""
        form_desc = ""
        if edit_id and categories:
            match = next((c for c in categories if c["id"] == edit_id), None)
            if match:
                form_name = match["name"]
                form_desc = match["description"] or ""
                
        with st.form("category_crud_form", clear_on_submit=True):
            cat_name = st.text_input("Category Name *", value=form_name)
            cat_desc = st.text_area("Description", value=form_desc)
            submitted = st.form_submit_button(f"{action} Category")
            
            if submitted:
                if not cat_name:
                    st.error("Name is required.")
                else:
                    payload = {"name": cat_name, "description": cat_desc}
                    if edit_id:
                        res = api_request("PUT", f"/api/categories/{edit_id}", data=payload)
                        st.session_state.edit_category_id = None
                        st.toast("Category updated!")
                    else:
                        res = api_request("POST", "/api/categories", data=payload)
                        st.toast("Category created!")
                    st.rerun()
        if edit_id:
            if st.button("Cancel Editing"):
                st.session_state.edit_category_id = None
                st.rerun()
                
    with list_col:
        st.markdown("#### Existing Categories")
        if categories:
            rows = ""
            for c in categories:
                rows += f"<tr><td><b>{c['name']}</b></td><td>{c['description'] or ''}</td></tr>"
                
            st.markdown(f'<table class="data-table"><thead><tr><th>Name</th><th>Description</th></tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
            
            # Action controls (inline selection list)
            selected_cat_action = st.selectbox("Modify Category", ["Select category..."] + [f"{c['name']} (ID: {c['id']})" for c in categories])
            if selected_cat_action != "Select category...":
                selected_id = int(selected_cat_action.split("ID: ")[1][:-1])
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("Edit Details", use_container_width=True):
                        st.session_state.edit_category_id = selected_id
                        st.rerun()
                with c2:
                    if st.button("Delete Category", type="primary", use_container_width=True):
                        if api_request("DELETE", f"/api/categories/{selected_id}"):
                            st.toast("Category deleted!")
                            st.rerun()

def view_admin_products():
    st.markdown("### Manage Product Catalog")
    
    prod_data = api_request("GET", "/api/products", params={"page_size": 100})
    categories = api_request("GET", "/api/categories")
    
    create_col, list_col = st.columns([1, 2])
    
    with create_col:
        edit_id = st.session_state.edit_product_id
        action = "Update" if edit_id else "Create"
        st.markdown(f"#### {action} Product")
        
        f_name = ""
        f_desc = ""
        f_price = 0.0
        f_stock = 0
        f_cat_id = 0
        f_img = ""
        f_active = True
        
        if edit_id and prod_data:
            match = next((p for p in prod_data["products"] if p["id"] == edit_id), None)
            if match:
                f_name = match["name"]
                f_desc = match["description"] or ""
                f_price = match["price"]
                f_stock = match["stock"]
                f_cat_id = match["category_id"] or 0
                f_img = match["image_url"] or ""
                f_active = match["is_active"]
                
        with st.form("product_crud_form", clear_on_submit=True):
            p_name = st.text_input("Product Name *", value=f_name)
            p_desc = st.text_area("Description", value=f_desc)
            p_price = st.number_input("Price ($) *", min_value=0.0, step=0.01, value=f_price)
            p_stock = st.number_input("Stock *", min_value=0, step=1, value=f_stock)
            
            cat_opts = ["No Category"]
            cat_map = {}
            default_cat_idx = 0
            if categories:
                for idx, c in enumerate(categories):
                    cat_opts.append(c["name"])
                    cat_map[c["name"]] = c["id"]
                    if c["id"] == f_cat_id:
                        default_cat_idx = idx + 1
            p_cat = st.selectbox("Category", cat_opts, index=default_cat_idx)
            p_img = st.text_input("Image URL", value=f_img)
            p_active = st.checkbox("Active (Visible to users)", value=f_active)
            
            submitted = st.form_submit_button(f"{action} Product")
            if submitted:
                if not p_name:
                    st.error("Name is required.")
                else:
                    payload = {
                        "name": p_name,
                        "description": p_desc,
                        "price": p_price,
                        "stock": int(p_stock),
                        "category_id": cat_map[p_cat] if p_cat != "No Category" else None,
                        "image_url": p_img,
                        "is_active": p_active
                    }
                    if edit_id:
                        api_request("PUT", f"/api/products/{edit_id}", data=payload)
                        st.session_state.edit_product_id = None
                        st.toast("Product updated!")
                    else:
                        api_request("POST", "/api/products", data=payload)
                        st.toast("Product created!")
                    st.rerun()
        if edit_id:
            if st.button("Cancel Product Editing"):
                st.session_state.edit_product_id = None
                st.rerun()
                
    with list_col:
        st.markdown("#### Catalog List")
        if prod_data and "products" in prod_data:
            products = prod_data["products"]
            rows = ""
            for p in products:
                status_str = '<span class="status-badge badge-delivered">Active</span>' if p['is_active'] else '<span class="status-badge badge-cancelled">Inactive</span>'
                rows += f"<tr><td><b>{p['name']}</b></td><td>${p['price']:.2f}</td><td>{p['stock']}</td><td>{status_str}</td></tr>"
            st.markdown(f'<table class="data-table"><thead><tr><th>Name</th><th>Price</th><th>Stock</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
            
            # Select action
            selected_prod_action = st.selectbox("Modify Product", ["Select product..."] + [f"{p['name']} (ID: {p['id']})" for p in products])
            if selected_prod_action != "Select product...":
                selected_id = int(selected_prod_action.split("ID: ")[1][:-1])
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("Edit Product Details", use_container_width=True):
                        st.session_state.edit_product_id = selected_id
                        st.rerun()
                with c2:
                    if st.button("Delete Product", type="primary", use_container_width=True):
                        if api_request("DELETE", f"/api/products/{selected_id}"):
                            st.toast("Product deactivated!")
                            st.rerun()

def view_admin_orders():
    st.markdown("### Order Fulfillment Pipeline")
    
    orders = api_request("GET", "/api/orders/all")
    if not orders or len(orders["orders"]) == 0:
        st.info("No orders found in the pipeline.")
        return
        
    rows = ""
    for o in orders["orders"]:
        rows += f"<tr><td><b>{o['order_number']}</b></td><td>Customer #{o['user_id']}</td><td>${o['total_amount']:.2f}</td><td>{render_badge(o['status'])}</td></tr>"
        
    st.markdown(f'<table class="data-table"><thead><tr><th>Order #</th><th>Customer</th><th>Amount</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
    
    # Manage status
    st.markdown("#### Update Order Status")
    selected_order = st.selectbox("Select Order", ["Select..."] + [f"{o['order_number']} (ID: {o['id']})" for o in orders["orders"]])
    if selected_order != "Select...":
        selected_id = int(selected_order.split("ID: ")[1][:-1])
        match_order = next((o for o in orders["orders"] if o["id"] == selected_id), None)
        if match_order:
            statuses = ["pending", "confirmed", "processing", "shipped", "delivered", "cancelled"]
            current_idx = statuses.index(match_order["status"])
            new_status = st.selectbox("New Status", statuses, index=current_idx)
            
            if st.button("Apply Status Change", use_container_width=True):
                payload = {"order_id": selected_id, "status": new_status}
                res = api_request("PUT", "/api/orders/status", data=payload)
                if res:
                    st.toast("Order status updated!")
                    st.rerun()

def view_admin_users():
    st.markdown("### User Accounts Management")
    users = api_request("GET", "/api/admin/users")
    if not users:
        st.error("Failed to load user accounts.")
        return
        
    rows = ""
    for u in users:
        role_icon = "🛡️ Admin" if u['role'] == "admin" else "👤 Customer"
        rows += f"<tr><td><b>{u['name']}</b></td><td>{u['email']}</td><td>{role_icon}</td></tr>"
        
    st.markdown(f'<table class="data-table"><thead><tr><th>Name</th><th>Email</th><th>Role</th></tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
    
    # Update role
    st.markdown("#### Promote / Demote Role")
    selected_user = st.selectbox("Select User", ["Select..."] + [f"{u['name']} - {u['email']} (ID: {u['id']})" for u in users])
    if selected_user != "Select...":
        selected_id = int(selected_user.split("ID: ")[1][:-1])
        match_user = next((u for u in users if u["id"] == selected_id), None)
        if match_user:
            new_role = st.selectbox("New Role", ["user", "admin"], index=0 if match_user["role"] == "user" else 1)
            if st.button("Apply Role Change", use_container_width=True):
                if match_user["id"] == st.session_state.user["id"]:
                    st.error("You cannot change your own role.")
                else:
                    res = api_request("PUT", f"/api/admin/users/{selected_id}/role", params={"role": new_role})
                    if res:
                        st.toast("User role updated!")
                        st.rerun()

# SIGN IN PAGE
def view_signin():
    st.subheader("Sign In")
    with st.form("signin_form"):
        email = st.text_input("Email Address *")
        password = st.text_input("Password *", type="password")
        submitted = st.form_submit_button("Sign In")
        
        if submitted:
            if not email or not password:
                st.error("Both fields are required.")
            else:
                res = api_request("POST", "/api/auth/login", data={"email": email, "password": password})
                if res:
                    st.session_state.token = res["access_token"]
                    st.session_state.user = res["user"]
                    st.session_state.current_page = "Home"
                    st.toast("Signed in successfully!")
                    st.rerun()

# REGISTER PAGE
def view_register():
    st.subheader("Create a New Account")
    with st.form("register_form"):
        name = st.text_input("Full Name *")
        email = st.text_input("Email Address *")
        password = st.text_input("Password *", type="password")
        submitted = st.form_submit_button("Register")
        
        if submitted:
            if not name or not email or not password:
                st.error("All fields are required.")
            else:
                res = api_request("POST", "/api/auth/register", data={"name": name, "email": email, "password": password})
                if res:
                    st.session_state.token = res["access_token"]
                    st.session_state.user = res["user"]
                    st.session_state.current_page = "Home"
                    st.toast("Account created successfully!")
                    st.rerun()

# 9. Main Application Router
if st.session_state.current_page == "Home":
    view_home()
elif st.session_state.current_page == "Products":
    view_catalog()
elif st.session_state.current_page == "Cart":
    view_cart()
elif st.session_state.current_page == "My Orders":
    view_orders()
elif st.session_state.current_page == "Admin Panel":
    view_admin()
elif st.session_state.current_page == "Sign In":
    view_signin()
elif st.session_state.current_page == "Register":
    view_register()
