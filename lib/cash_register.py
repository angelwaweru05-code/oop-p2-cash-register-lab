#!/usr/bin/env python3


class CashRegister:
    """A simple cash register that tracks items, totals and transactions."""

    def __init__(self, discount=0):
        # Start at 0 so an invalid discount never leaves the attribute unset.
        self._discount = 0
        self.discount = discount

        self.total = 0
        self.items = []

        # Each transaction stores the item, its unit price and quantity.
        self.previous_transactions = []

    @property
    def discount(self):
        """The percentage discount applied to the total (0-100)."""
        return self._discount

    @discount.setter
    def discount(self, value):
        # Only whole-number percentages between 0 and 100 are valid.
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item to the register, increasing the total and item list."""
        self.total += price * quantity

        # Keep one entry per unit so the list reflects the quantity bought.
        self.items.extend([item] * quantity)

        # Record the transaction so it can be voided later.
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Apply the configured percentage discount to the current total."""
        # With no discount configured (or nothing sold) there is nothing to do.
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (1 - self.discount / 100), 2)

        # :g drops a trailing ".0" so a total of 800.0 prints as $800.
        print(f"After the discount, the total comes to ${self.total:g}.")

    def void_last_transaction(self):
        """Remove the most recent transaction and adjust the total and items."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()

        self.total -= transaction["price"] * transaction["quantity"]

        # Remove one item entry per unit from the end of the list.
        for _ in range(transaction["quantity"]):
            self.items.pop()
