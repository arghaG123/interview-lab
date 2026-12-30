from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, select, event
from sqlalchemy.orm import declarative_base, relationship, Session, joinedload, selectinload

engine = create_engine("sqlite:///:memory:")
Base = declarative_base()

query_count = 0


@event.listens_for(engine, "before_cursor_execute")
def count_queries(conn, cursor, statement, parameters, context, executemany):
    global query_count
    query_count += 1
    print(f"  [SQL #{query_count}] {statement}")


class Customer(Base):  # <-- Fixed (was Custormer)
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    orders = relationship("Order", back_populates="customer")


class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    customer = relationship("Customer", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")  # <-- Fixed (was order_item)


class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_name = Column(String)
    order = relationship("Order", back_populates="items")


Base.metadata.create_all(engine)

with Session(engine) as session:
    for i in range(1, 6):
        customer = Customer(name=f"Customer_{i}")  # <-- Fixed (was Custormer)
        order = Order(customer=customer)
        order.items = [  # <-- Fixed: list [], not set {}
            OrderItem(product_name=f"Laptop_{i}"),
            OrderItem(product_name=f"Mouse_{i}"),
        ]
        session.add(order)
    session.commit()

print("----Test 1 : Lazy loading with N+1 query-----")
query_count = 0
with Session(engine) as session:
    orders = session.scalars(select(Order)).all()  # <-- Fixed: scalars (plural)
    for order in orders:  # <-- Fixed: for order in orders
        print(f"Order #{order.id} -> {order.customer.name} ({len(order.items)} items)")
print(f"Total queries fired (Bad): {query_count}")

print("\n---Test 2 : Eager loading (N+1 bug fixed)---")
query_count = 0
with Session(engine) as session:
    stmt = select(Order).options(  # <-- Fixed: capital Order
        joinedload(Order.customer),
        selectinload(Order.items),
    )

    orders = session.scalars(stmt).unique().all()  # <-- Fixed: scalars (plural)
    for order in orders:  # <-- Fixed: for order in orders
        print(f"Order #{order.id} -> {order.customer.name} ({len(order.items)} items)")
print(f"Total queries fired (Good): {query_count}")