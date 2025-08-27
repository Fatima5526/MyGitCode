# Open Site
from Navigation import Navigation
from ProductSelection import Product
from Checkout import Checkout

nav = Navigation()
driver = nav.open_site()

prod = Product(driver)
prod.add_product()

checkout = Checkout(driver)
checkout.place_order()