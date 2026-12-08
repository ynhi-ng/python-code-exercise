Task 1 - Sale Reporting
Background
You have been hired to assist with the generation of reports for a supermarket. Until now employees at the stores have had to stay behind after closing to tally up all the sales for the day and send a report back to the main office. Your task is to help automate the generation of these reports and help the employees get home on time.

The supermarket will provide your program with their many records of sale. A single record of a sale is:

An "item type" (a str) of what was sold,

An "item quantity" (an int) of how many units were sold,

and a "sale total" (a float) of how many dollars where charged for this sale.

The reports that the employees produce include:

Identifying and listing all of the records of sale which contain errors.

Summarising the day's business by item.

One example of the summaries that employees produce is provided below:

+-Item Type-+-Units Sold-+-Sales Made-+-Average Income-+-Errors-+
| apple     | 4 unit(s)  | 2 sale(s)  | $4.0 per sale  | 0      |
+-----------+------------+------------+----------------+--------+
| orange    | 0 unit(s)  | 1 sale(s)  | $0.0 per sale  | 1      |
+-----------+------------+------------+----------------+--------+
| carrot    | 0 unit(s)  | 1 sale(s)  | $0.0 per sale  | 1      |
+-----------+------------+------------+----------------+--------+
| tangerine | 0 unit(s)  | 1 sale(s)  | $0.0 per sale  | 1      |
+-----------+------------+------------+----------------+--------+

We can break down the statistics on a couple of examples:

+-Item Type-+-Units Sold-+-Sales Made-+-Average Income-+-Errors-+
| apple     | 4 unit(s)  | 2 sale(s)  | $4.0 per sale  | 0      |
+-----------+------------+------------+----------------+--------+

A total of 4 units of apples are confirmed to have been sold today across 2 sales transactions, making an average income of $4 per sale. No sales transactions for apples contained any errors.

+-Item Type-+-Units Sold-+-Sales Made-+-Average Income-+-Errors-+
| orange    | 0 unit(s)  | 1 sale(s)  | $0.0 per sale  | 1      |
+-----------+------------+------------+----------------+--------+

A total of 0 oranges are confirmed to have been sold today across 1 sales transactions, making an average income of $0 per sale. The one sales transaction for oranges contains errors.

That the sales transaction for oranges had an error explains why that sale wasn't counted in the units sold, or the average income. Let's see the record of that sale:

+-Item Type-+-Units Sold-+-Sale Total-+
| orange    | 1 unit(s)  | $2.0       |
+-----------+------------+------------+

Ah, I see the error! If we consult the supermarket's prices for oranges we see

+-Item Type-+-Price-+
| orange    | $3.0  |
+-----------+-------+

Selling one orange should be charged $3 in the record of sale, but this says $2 were charged instead. All the records of sale which contain errors like these must be filtered out before counting how many units of the item were sold, or the average income per sale.

Description
Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line `if __name__ == "__main__":`. It ensures that the code below only runs when you use the `Run` button, and not when you use the `Test` button.

def is_valid_sale(price, item_type, item_quantity, sale_total): receives as input a dictionary containing the supermarket's prices for all items they carry (str keys & float values), an "item type" (a str), an "item quantity" of units sold (an int), and a "sale total" (a float). It returns whether or not the sale is valid. A sale is valid if:

It's "item type" is something the supermarket carries.

The "sale total" matches the calculated charge for the sold units.

def flag_invalid_sales(price, sales): receives as input a dictionary containing the supermarket's prices for all item's they carry (str keys & float values), and list of "records of sale" (a list). It returns a list of all sales which were invalid as per the rules of is_valid_sale.

The sales list should not be modified by running this function.

Any changes made to the contents of the sales list after flag_invalid_sales has returned should not effect the contents of the returned invalid sales and vice versa.

def generate_sales_report(price, sales): receives as input a dictionary containing the supermarket's prices for all item's they carry (str keys & float values), and a list of "records of sale" (a list). It returns a dictionary summarising the day's business by item, like the example given in the background.

All "item type"s included in the price dictionary of "item types and prices" must appear in the summary report.

The number of units sold and average income per sale must not include any erroneous records of sale in its calculation.

Note: You can assume that the inputs given to all your functions are of the correct type.

Examples

1/
``` 
price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}

is_valid_sale(price,"apple",1,2.0) # One apple sells for $2
# True

is_valid_sale(price,"orange",1,2.0) # One orange sells for $3, not $2
# False
```
2/ 
```
price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
sales = [
        ["apple", 1, 2.0],
        ["apple", 3, 6.0],
        ["orange", 1, 2.0], # 1 orange would cost $3, not $2
        ["carrot", 1, 8.0]  # No carrots in `price`
    ]

flag_invalid_sales(price,sales)
# [['orange', 1, 2.0],
#  ['carrot', 1, 8.0]
# ]
```

3/ 
```
price = {"apple": 2.0, "orange": 3.0, "tangerine": 4.0}
sales = [
        ["apple", 1, 2.0],
        ["apple", 3, 6.0], # Two sales of apples have an average price of 4 per sale
        ["orange", 1, 2.0],
        ["carrot", 1, 8.0]
    ]

generate_sales_report(price,sales)
# {'apple': (4, 2, 4.0, 0),
#  'orange': (0, 1, 0.0, 1),
#  'carrot': (0, 1, 0.0, 1),
#  'tangerine': (0, 0.0, 0, 0)
# }
```