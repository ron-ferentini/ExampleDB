from sqlalchemy import create_engine, Integer, String, Float, ForeignKey, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

engine = create_engine('mysql+mysqlconnector://root:Yankee%40143@localhost/exampledb')

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    orders: Mapped[list["Order"]] = relationship("Order", back_populates="user")

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    orders: Mapped[list["Order"]] = relationship("Order", back_populates="product")

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    status: Mapped[bool] = mapped_column(default=False, nullable=False)
    user: Mapped["User"] = relationship("User", back_populates="orders")
    product: Mapped["Product"] = relationship("Product", back_populates="orders")


# Create all tables in the database
Base.metadata.create_all(engine)
# create a new session
session = Session(engine)

# Create a new user
new_user = User(name='James Brown', email='james.brown@example.com')
session.add(new_user)
session.commit()

# Create a new user
new_user = User(name='John Smith', email='john.smith@example.com')
session.add(new_user)
session.commit()

# Create a new user
new_user = User(name='Ron Ferentini', email='ron.ferentini@example.com')
session.add(new_user)
session.commit()

# Create a new product
new_product = Product(name='Laptop', price=999.99)
session.add(new_product)
session.commit()

# Create a new product
new_product = Product(name='Smartphone', price=499.99)
session.add(new_product)
session.commit()

# Create a new product
new_product = Product(name='Tablet', price=299.99)
session.add(new_product)
session.commit()


# create orders for users
query = select(User).where(User.email == 'james.brown@example.com')
user = session.execute(query).scalars().first()
if user:
    itemquery = select(Product).where(Product.name == 'Laptop')
    product = session.execute(itemquery).scalars().first()
    if product:
        new_order = Order(user_id=user.id, product_id=product.id, quantity=2, status=True)
        session.add(new_order)
        session.commit() 
        
query = select(User).where(User.email == 'james.brown@example.com')
user = session.execute(query).scalars().first()
if user:
    itemquery = select(Product).where(Product.name == 'Smartphone')
    product = session.execute(itemquery).scalars().first()
    if product:
        new_order = Order(user_id=user.id, product_id=product.id, quantity=1, status=False)
        session.add(new_order)
        session.commit()
        
query = select(User).where(User.email == 'john.smith@example.com')
user = session.execute(query).scalars().first()
if user:
    itemquery = select(Product).where(Product.name == 'Tablet')
    product = session.execute(itemquery).scalars().first()
    if product:
        new_order = Order(user_id=user.id, product_id=product.id, quantity=3, status=False)
        session.add(new_order)
        session.commit()
        
query = select(User).where(User.email == 'john.smith@example.com')
user = session.execute(query).scalars().first()
if user:
    itemquery = select(Product).where(Product.name == 'Smartphone')
    product = session.execute(itemquery).scalars().first()
    if product:
        new_order = Order(user_id=user.id, product_id=product.id, quantity=1, status=True)
        session.add(new_order)
        session.commit()    

# Retrieve all users and print their information.        
query = select(User)
users = session.execute(query).scalars().all()
for user in users:  
    print(f"User: {user.name}, Email: {user.email}")

# Retrieve all products and print their name and price.
query = select(Product)
products = session.execute(query).scalars().all()
for product in products:
    print(f"Product: {product.name}, Price: {product.price}")
    
# Retrieve all orders, showing the user’s name, product name, and quantity.
query = select(Order)
orders = session.execute(query).scalars().all()
for order in orders:
    user = order.user
    product = order.product
    print(f"Order: {user.name} ordered {order.quantity} of {product.name} at ${product.price} each")

# Update a product’s price.
query = select(Product).where(Product.name == 'Laptop')
product = session.execute(query).scalars().first()
if product:
    product.price = 899.99
    session.commit()

# Delete a user by ID.
query = select(User).where(User.email == 'ron.ferentini@example.com')
user = session.execute(query).scalars().first()
if user:
    session.delete(user)
    session.commit()
    
# Query all orders that are not shipped.
query = select(Order).where(Order.status == False)
unshipped_orders = session.execute(query).scalars().all()
for order in unshipped_orders:
    user = order.user
    product = order.product
    print(f"Unshipped Order: {user.name} ordered {order.quantity} of {product.name}")

# Count the total number of orders per user.
query = select(User)
users = session.execute(query).scalars().all()
for user in users:
    order_count = session.query(Order).filter(Order.user_id == user.id).count()
    print(f"User {user.name} has {order_count} orders.")