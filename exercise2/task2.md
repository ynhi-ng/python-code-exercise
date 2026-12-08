Task 2 - That's Not My Department
Background
The employees have been able to generate the reports much faster with the assistance of your program. However they have mentioned to management that there is a lot of duplicated work between departments. You have been tasked with writing another program which will reduce the duplicated work across departments.

The source of the problem is that different departments and storefronts of the supermarket can carry different items, or carry the same item at different prices between storefronts. For example:

Department 1:
+-Item Type-+-Price-+
| apple     | $2.0  |
+-----------+-------+
| orange    | $3.0  |
+-----------+-------+
| tangerine | $4.0  |
+-----------+-------+

Department 2:
+-Item Type-+-Price-+
| apple     | $2.0  |
+-----------+-------+
| orange    | $1.5  |
+-----------+-------+
| tangerine | $4.0  |
+-----------+-------+
| carrot    | $2.5  |
+-----------+-------+

Here Department 1 and Department 2 are mostly the same, but differ in their pricing of oranges, and Department 2 also carries carrots in their inventory. We can extract these differences of Department 2 into this "patch" table:

Department 2 Patch:
+-Item Type-+-Price-+
| orange    | $1.5  |
+-----------+-------+
| carrot    | $2.5  |
+-----------+-------+

Now if we were to overlay this Department 2 Patch table with the Department 1 table, we can get back the original Department 2 table.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line `if __name__ == "__main__":`. It ensures that the code below only runs when you use the `Run` button, and not when you use the `Test` button.

def patch_item_price(price, patch): receives as input a dictionary containing the supermarket's standard prices and items they carry (str keys & float values), and "patch" dictionary to be applied. It returns a dictionary produced by overlaying the "patch" dictionary onto the standard prices and items.

def generate_sales_reports(price, patch, sales): receives as input a dictionary containing the supermarket's standard prices and items they carry (str keys & float values), a "patch" dictionary for any departments which deviate from the standard prices and items (str keys & dict values), and a list of "records of sale" now including the department which made the sale. It returns a list of sales reports as in Task 1, each item in the list is a triple of a "department", their sales report, and a list of the erroneous "records of sale" entered by that department.

All departments present in the sales list must have a single entry in the returned list.

Note: You can assume that the inputs given to all your functions are of the correct type.

Examples

price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
patch = {}

patch_item_price(price,patch)
# {"apple": 2.0,
#  "orange": 3.0,
#  "tangerine": 4.0
# }

---

price = {"apple": 2.0, "orange": 3.0}
patch = {"tangerine": 4.0}

patch_item_price(price,patch)
# {"apple": 2.0,
#  "orange": 3.0,
#  "tangerine": 4.0
# }

---

price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
patch = {"orange": 6.0}

patch_item_price(price,patch)
# {"apple": 2.0,
#  "orange": 6.0,
#  "tangerine": 4.0
# }

---

price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
patch = {}
sales = [
        ["dep1","apple", 1, 2.0],
        ["dep1","apple", 3, 6.0],
        ["dep1","orange", 1, 2.0],
        ["dep1","carrot", 1, 8.0]
    ]

generate_sales_reports(price,patch,sales)
# [('dep1', {'apple': (4, 2, 4.0, 0),
#            'orange': (0, 1, 0.0, 1),
#            'carrot': (0, 1, 0.0, 1),
#            'tangerine': (0, 0.0, 0, 0)
#           },
#           [['orange', 1, 2.0],
#            ['carrot', 1, 8.0]
#           ])
# ]

---

price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
patch = {
        "dep2": {"carrot": 2.5}
    }
sales = [
        ["dep1","apple", 1, 2.0],
        ["dep1","apple", 3, 6.0],
        ["dep1","orange", 1, 2.0],
        ["dep1","carrot", 1, 8.0],
        ["dep2","orange", 3, 9.0],
        ["dep2","carrot", 2, 5.0],
        ["dep2","apricot", 1, 9.0],
        ["dep3","apricot", 1, 9.0],
    ]

generate_sales_reports(price,patch,sales)
# [('dep1', {'apple': (4, 2, 4.0, 0),
#            'orange': (0, 1, 0.0, 1),
#            'carrot': (0, 1, 0.0, 1),
#            'tangerine': (0, 0, 0.0, 0)
#           },
#           [['orange', 1, 2.0],
#            ['carrot', 1, 8.0]
#           ]),
#  ('dep2', {'orange': (3, 1, 9.0, 0),
#            'carrot': (2, 1, 5.0, 0),
#            'apricot': (0, 1, 0.0, 1),
#            'apple': (0, 0, 0.0, 0),
#            'tangerine': (0, 0, 0.0, 0)
#           },
#           [['apricot', 1, 9.0]
#            ]),
#  ('dep3', {'apricot': (0, 1, 0.0, 1),
#            'apple': (0, 0, 0.0, 0),
#            'orange': (0, 0, 0.0, 0),
#            'tangerine': (0, 0, 0.0, 0)
#           },
#           [['apricot', 1, 9.0]])
# ]





