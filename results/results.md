##  Total Sales Revenue
 total_revenue | total_orders | avg_order_value
---------------+--------------+-----------------
 3810835036.73 |        25512 |       149374.22

 ## Top 10 customers by revenue
 customer_id | first_name | last_name |            email             | customer_segment | num_orders | total_spent | avg_order_value
-------------+------------+-----------+------------------------------+------------------+------------+-------------+-----------------
        7855 | Frank      | Davis     | customer7855@retailstore.com | Regular          |          1 |   525874.58 |       525874.58
        7839 | Micheal    | Clark     | customer7839@retailstore.com | Budget           |          1 |   515002.39 |       515002.39
        9667 | Dawn       | Andrews   | customer9667@retailstore.com | Premium          |          1 |   511338.52 |       511338.52
        9553 | Allison    | Dickerson | customer9553@retailstore.com | Budget           |          1 |   504983.81 |       504983.81
        6965 | Amy        | Bennett   | customer6965@retailstore.com | Budget           |          1 |   500646.52 |       500646.52
        5326 | Benjamin   | Cortez    | customer5326@retailstore.com | Regular          |          1 |   498992.70 |       498992.70
        1508 | Monica     | Harmon    | customer1508@retailstore.com | Budget           |          1 |   495859.47 |       495859.47
        2789 | Robert     | Watson    | customer2789@retailstore.com | Regular          |          1 |   488807.50 |       488807.50
        6708 | Eric       | Morton    | customer6708@retailstore.com | Regular          |          1 |   479470.72 |       479470.72
        3840 | Erin       | Cook      | customer3840@retailstore.com | Regular          |          1 |   477684.09 |       477684.09

## Sales by Product Category
  category   | num_orders | units_sold | total_revenue | avg_revenue_per_order
-------------+------------+------------+---------------+-----------------------
 Home        |      13868 |      38233 | 1017093292.65 |              52926.75
 Books       |      14015 |      38771 |  967592530.31 |              49942.84
 Electronics |      13921 |      38349 |  917497776.99 |              47677.08
 Clothing    |      13665 |      37951 |  908651436.78 |              48028.51

## Month-over-Month Sales growth
           month           | monthly_revenue | num_orders | prev_month_revenue | mom_growth_percent
---------------------------+-----------------+------------+--------------------+--------------------
 2026-03-01 00:00:00+05:30 |    138355279.05 |        936 |       142054412.34 |              -2.60
 2026-02-01 00:00:00+05:30 |    142054412.34 |        961 |       162141226.30 |             -12.39
 2026-01-01 00:00:00+05:30 |    162141226.30 |       1083 |       165927076.22 |              -2.28
 2025-12-01 00:00:00+05:30 |    165927076.22 |       1111 |       145459151.52 |              14.07
 2025-11-01 00:00:00+05:30 |    145459151.52 |        997 |       164020626.97 |             -11.32
 2025-10-01 00:00:00+05:30 |    164020626.97 |       1102 |       158307592.48 |               3.61
 2025-09-01 00:00:00+05:30 |    158307592.48 |       1071 |       164437999.12 |              -3.73
 2025-08-01 00:00:00+05:30 |    164437999.12 |       1106 |       162988673.45 |               0.89
 2025-07-01 00:00:00+05:30 |    162988673.45 |       1097 |       148930748.40 |               9.44
 2025-06-01 00:00:00+05:30 |    148930748.40 |       1029 |       165045883.67 |              -9.76
 2025-05-01 00:00:00+05:30 |    165045883.67 |       1073 |       144973262.16 |              13.85
 2025-04-01 00:00:00+05:30 |    144973262.16 |        969 |       170113054.59 |             -14.78
 2025-03-01 00:00:00+05:30 |    170113054.59 |       1154 |       151860399.38 |              12.02
 2025-02-01 00:00:00+05:30 |    151860399.38 |       1000 |       172950509.43 |             -12.19
 2025-01-01 00:00:00+05:30 |    172950509.43 |       1121 |       162671021.51 |               6.32
 2024-12-01 00:00:00+05:30 |    162671021.51 |       1067 |       156456686.57 |               3.97
 2024-11-01 00:00:00+05:30 |    156456686.57 |       1043 |       161677360.94 |              -3.23
 2024-10-01 00:00:00+05:30 |    161677360.94 |       1066 |       156937493.36 |               3.02
 2024-09-01 00:00:00+05:30 |    156937493.36 |       1060 |       166004980.08 |              -5.46
 2024-08-01 00:00:00+05:30 |    166004980.08 |       1095 |       155584030.70 |               6.70
 2024-07-01 00:00:00+05:30 |    155584030.70 |       1033 |       148064184.96 |               5.08
 2024-06-01 00:00:00+05:30 |    148064184.96 |       1035 |       158540185.97 |              -6.61
 2024-05-01 00:00:00+05:30 |    158540185.97 |       1065 |       164747366.84 |              -3.77
 2024-04-01 00:00:00+05:30 |    164747366.84 |       1089 |        22585830.72 |             629.43
 2024-03-01 00:00:00+05:30 |     22585830.72 |        149 |                    |

## Customer lifetime value (clv)
customer_segment | num_customers |  avg_clv  | avg_orders_per_customer |  avg_aov
------------------+---------------+-----------+-------------------------+-----------
 Regular          |          4992 | 417162.16 |                    2.58 | 148728.45
 Premium          |          2031 | 415242.00 |                    2.52 | 150218.64
 Budget           |          2977 | 410230.34 |                    2.52 | 148775.98

## Product performance with Profit Margin
 product_id |             product_name             |  category   | units_sold |   revenue   | total_cost |   profit   | profit_margin_percent | margin_category
------------+--------------------------------------+-------------+------------+-------------+------------+------------+-----------------------+-----------------
        306 | Mcdonald LLC Rug                     | Home        |        357 | 17351138.91 | 7521747.24 | 9829391.67 |                 56.65 | High Margin
        182 | Orr, Maxwell and Ayala Hat           | Clothing    |        320 | 15885244.80 | 6742179.20 | 9143065.60 |                 57.56 | High Margin
        185 | Young Ltd Jacket                     | Clothing    |        363 | 15809586.54 | 6862932.45 | 8946654.09 |                 56.59 | High Margin
        108 | Watts Ltd Tablet                     | Electronics |        351 | 16493714.64 | 7881171.48 | 8612543.16 |                 52.22 | High Margin
        348 | Ramirez and Sons Lamp                | Home        |        327 | 15074121.21 | 6625216.20 | 8448905.01 |                 56.05 | High Margin
         67 | Bennett, Bates and Thompson Phone    | Electronics |        310 | 14147687.00 | 5767453.90 | 8380233.10 |                 59.23 | High Margin
        136 | Collins-Diaz Jacket                  | Clothing    |        339 | 16435882.77 | 8178808.92 | 8257073.85 |                 50.24 | High Margin
         42 | Rush, Fleming and Parrish Speaker    | Electronics |        314 | 15585185.90 | 7347917.14 | 8237268.76 |                 52.85 | High Margin
        356 | Smith-Garner Table                   | Home        |        325 | 15025910.25 | 6811064.00 | 8214846.25 |                 54.67 | High Margin
        419 | Morris, Evans and Weeks Comic        | Books       |        314 | 15579351.78 | 7408359.00 | 8170992.78 |                 52.45 | High Margin
         76 | Fox Ltd Tablet                       | Electronics |        353 | 16096072.82 | 8025589.14 | 8070483.68 |                 50.14 | High Margin
         86 | Wood-Johnson Phone                   | Electronics |        302 | 13252388.16 | 5362629.10 | 7889759.06 |                 59.53 | High Margin
        155 | Robinson-Walton Jacket               | Clothing    |        338 | 13408967.00 | 5533688.68 | 7875278.32 | 

## Customer Retention Cohort Analysis
total_customers | customers_with_second_purchase | repeat_purchase_rate | returned_within_90_days | retention_rate_90d 
 -----------------+--------------------------------+----------------------+-------------------------+--------------------           
 9189 |                           7252 |                78.92 |                    2425 |              26.39

## Running Total Revenue by Month
           month           | monthly_revenue | cumulative_revenue
---------------------------+-----------------+--------------------
 2024-03-01 00:00:00+05:30 |     22585830.72 |        22585830.72
 2024-04-01 00:00:00+05:30 |    164747366.84 |       187333197.56
 2024-05-01 00:00:00+05:30 |    158540185.97 |       345873383.53
 2024-06-01 00:00:00+05:30 |    148064184.96 |       493937568.49
 2024-07-01 00:00:00+05:30 |    155584030.70 |       649521599.19
 2024-08-01 00:00:00+05:30 |    166004980.08 |       815526579.27
 2024-09-01 00:00:00+05:30 |    156937493.36 |       972464072.63
 2024-10-01 00:00:00+05:30 |    161677360.94 |      1134141433.57
 2024-11-01 00:00:00+05:30 |    156456686.57 |      1290598120.14
 2024-12-01 00:00:00+05:30 |    162671021.51 |      1453269141.65
 2025-01-01 00:00:00+05:30 |    172950509.43 |      1626219651.08
 2025-02-01 00:00:00+05:30 |    151860399.38 |      1778080050.46
 2025-03-01 00:00:00+05:30 |    170113054.59 |      1948193105.05
 2025-04-01 00:00:00+05:30 |    144973262.16 |      2093166367.21
 2025-05-01 00:00:00+05:30 |    165045883.67 |      2258212250.88
 2025-06-01 00:00:00+05:30 |    148930748.40 |      2407142999.28
 2025-07-01 00:00:00+05:30 |    162988673.45 |      2570131672.73
 2025-08-01 00:00:00+05:30 |    164437999.12 |      2734569671.85
 2025-09-01 00:00:00+05:30 |    158307592.48 |      2892877264.33
 2025-10-01 00:00:00+05:30 |    164020626.97 |      3056897891.30
 2025-11-01 00:00:00+05:30 |    145459151.52 |      3202357042.82
 2025-12-01 00:00:00+05:30 |    165927076.22 |      3368284119.04
 2026-01-01 00:00:00+05:30 |    162141226.30 |      3530425345.34
 2026-02-01 00:00:00+05:30 |    142054412.34 |      3672479757.68
 2026-03-01 00:00:00+05:30 |    138355279.05 |      3810835036.73

## Top 3 Products per Category
 category   |           product_name            | units_sold |   revenue   | rank_in_category
-------------+-----------------------------------+------------+-------------+------------------
 Books       | Levy, Nguyen and Davis Comic      |        380 | 15695284.40 |                1
 Books       | Robles-Schmidt Non-Fiction        |        372 |  2043909.36 |                2
 Books       | Yang LLC Magazine                 |        368 |  2400957.12 |                3
 Clothing    | Young Ltd Jacket                  |        363 | 15809586.54 |                1
 Clothing    | Todd LLC Shoes                    |        348 | 10291122.12 |                2
 Clothing    | Gonzalez PLC Jacket               |        347 |  1687814.94 |                3
 Electronics | Garza-Obrien Tablet               |        389 | 15590983.85 |                1
 Electronics | Hill, Davis and Wright Camera     |        370 | 16061907.20 |                2
 Electronics | Hernandez Group Phone             |        368 |  3931579.52 |                3
 Home        | Buck Ltd Lamp                     |        375 | 14236125.00 |                1
 Home        | Sanders, Carney and Bonilla Chair |        364 | 10608947.44 |                2
 Home        | Mcdonald LLC Rug                  |        357 | 17351138.91 |                3

## Customer RFM Segmentation
 customer_id | first_name | last_name |            email             | last_order_date | days_since_last_order | num_orders | total_spent | recency_score | frequency_score | monetary_score | customer_segment
-------------+------------+-----------+------------------------------+-----------------+-----------------------+------------+-------------+---------------+-----------------+----------------+------------------
        2167 | Jack       | Conway    | customer2167@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
          49 | Michael    | Ruiz      | customer49@retailstore.com   |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        7174 | Katrina    | Acosta    | customer7174@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        4777 | Lisa       | Smith     | customer4777@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        5383 | Michele    | Hall      | customer5383@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
         134 | Julie      | Ortega    | customer134@retailstore.com  |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        9338 | Jasmine    | Campbell  | customer9338@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        3991 | Carlos     | Cameron   | customer3991@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        6049 | Joshua     | Gross     | customer6049@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers
        3554 | Russell    | Henson    | customer3554@retailstore.com |                 |                       |          0 |             |             1 |               1 |              5 | Lost Customers


## Products Out of Stock
 product_id |    product_name     | stock_quantity
------------+---------------------+----------------
        283 | Nielsen-Snow Mirror |              0
        332 | Martinez-King Sofa  |              0


## Average Order Value by Customer Segment
customer_segment | avg_order_value
------------------+-----------------
 Regular          |       149152.95
 Budget           |       149234.35
 Premium          |       150135.30


## Sales by Day of Week
day_of_week | total_sales
-------------+--------------
           0 | 549643701.14
           1 | 533841594.71
           2 | 552385967.45
           3 | 556485391.10
           4 | 537344287.93
           5 | 544174658.28
           6 | 536959436.12

## Year-over-Year Growth 
 year |    revenue    |   prev_year   | yoy_growth
------+---------------+---------------+------------
 2024 | 1453269141.65 |               |
 2025 | 1915014977.39 | 1453269141.65 |      31.77
 2026 |  442550917.69 | 1915014977.39 |     -76.89

## Customers Not Ordered in Last 6 Months(Churn risk)
customer_id | first_name | last_name | last_order_date | days_since_last_order
-------------+------------+-----------+-----------------+-----------------------
           1 | Brooke     | Harris    | 2025-09-06      |                   205
           3 | Debbie     | Payne     | 2025-05-29      |                   305
           4 | Benjamin   | Mcdaniel  | 2024-07-04      |                   634
           6 | Jason      | Chapman   | 2024-06-28      |                   640
          11 | Clayton    | Stewart   | 2025-07-05      |                   268
          12 | Melissa    | Lowery    | 2025-09-29      |                   182
          13 | Bradley    | Johnson   | 2024-10-17      |                   529
          14 | Joshua     | Cooper    | 2025-08-27      |                   215
          15 | Debra      | Guzman    | 2025-04-05      |                   359
          16 | Kristi     | Alexander | 2025-09-02      |                   209


## Return Rate by Product Category
 category   |   returned_rate
-------------+--------------------
 Electronics | 5.1350037562419904
 Home        | 5.4075511644318984
 Books       | 4.8706441393875396
 Clothing    | 5.0505504381037969

## Cancelled Orders
 cancelled_orders | cancellation_rate
------------------+-------------------
             2976 |              9.92

## Geographic Sales Distribution
    state      | total_sales
----------------+-------------
 Wyoming        | 95072109.55
 Minnesota      | 90706226.89
 Missouri       | 90501501.11
 New Jersey     | 89523941.73
 Arkansas       | 84392380.11
 Kentucky       | 84212706.54
 Wisconsin      | 82149010.38
 Nebraska       | 82096379.27
 Arizona        | 82020970.37
 Illinois       | 81610075.02
 Virginia       | 81517692.93
 Washington     | 81305858.51
 Utah           | 80985775.18
 Hawaii         | 80925271.55
 Florida        | 80669844.61
 Georgia        | 80404806.65
 Montana        | 79746475.31
 Pennsylvania   | 79384447.25
 New York       | 79099493.15
 Massachusetts  | 79091643.81
 Ohio           | 78978169.04

## Monthly Seasonilty Analysis
 month |      avg_sales
-------+---------------------
     1 | 152037.992617967332
     2 | 149880.067169811321
     3 | 147858.045716837874
     4 | 150495.932458697765
     5 | 151349.892254443405
     6 | 143892.894069767442
     7 | 149564.649835680751
     8 | 150133.111858246252
     9 | 147932.935635851713
    10 | 150229.699220479705
    11 | 147997.959848039216
    12 | 150871.486561065197

## Frequently Bought Together
 product_1 | product_2 | frequency
-----------+-----------+-----------
       130 |       489 |         9
       106 |       259 |         7
       276 |       310 |         7
       151 |       176 |         7
       262 |       396 |         7
        68 |       462 |         6
        90 |        95 |         6
       120 |       410 |         6
        60 |       175 |         6
        86 |       159 |         6

## Customer Acquisition Trend
           month           | new_customers
---------------------------+---------------
 2023-03-01 00:00:00+05:30 |            32
 2023-04-01 00:00:00+05:30 |           247
 2023-05-01 00:00:00+05:30 |           320
 2023-06-01 00:00:00+05:30 |           295
 2023-07-01 00:00:00+05:30 |           299
 2023-08-01 00:00:00+05:30 |           244
 2023-09-01 00:00:00+05:30 |           268
 2023-10-01 00:00:00+05:30 |           272
 2023-11-01 00:00:00+05:30 |           255
 2023-12-01 00:00:00+05:30 |           265

## Average Time Between Orders
 customer_id |        avg_gap
-------------+------------------------
           1 |    21.5000000000000000
           2 |    76.2500000000000000
           5 |    77.0000000000000000
           7 |   159.0000000000000000
           8 | 1.00000000000000000000
           9 |   259.0000000000000000
          11 |   138.0000000000000000
          12 |   178.3333333333333333
          14 |   394.0000000000000000
          15 |   105.0000000000000000

## Products with Highest Profit Margins
 product_id |              product_name              |  category   |  price   |   cost   | profit_per_unit | profit_margin_pct | units_sold | total_profit
------------+----------------------------------------+-------------+----------+----------+-----------------+-------------------+------------+--------------
        210 | Holmes, Maxwell and Jenkins Pants      | Clothing    | 24035.47 |  9615.97 |        14419.50 |             59.99 |        293 |   4224913.50
        292 | Johnson Ltd Chair                      | Home        | 25322.07 | 10140.92 |        15181.15 |             59.95 |        306 |   4645431.90
        331 | Reynolds, Hernandez and Johnson Mirror | Home        | 14603.17 |  5863.40 |         8739.77 |             59.85 |        319 |   2787986.63
        112 | Love-Lopez Camera                      | Electronics | 40050.10 | 16100.12 |        23949.98 |             59.80 |        274 |   6562294.52
         98 | Pope, Santana and Smith Laptop         | Electronics |  8036.69 |  3233.44 |         4803.25 |             59.77 |        286 |   1373729.50
        225 | Ross, Vang and Wade Dress              | Clothing    | 25388.27 | 10254.28 |        15133.99 |             59.61 |        302 |   4570464.98
        199 | Hanna and Sons Pants                   | Clothing    | 17575.39 |  7104.66 |        10470.73 |             59.58 |        302 |   3162160.46
         86 | Wood-Johnson Phone                     | Electronics | 43882.08 | 17757.05 |        26125.03 |             59.53 |        302 |   7889759.06
        167 | Walters-Collins Shoes                  | Clothing    | 12608.39 |  5108.46 |         7499.93 |             59.48 |        327 |   2452477.11
        334 | Mercer, Alexander and Dougherty Sofa   | Home        | 11455.52 |  4644.32 |         6811.20 |             59.46 |        278 |   1893513.60
        269 | Lopez Ltd Rug                          | Home        |  9714.96 |  3949.37 |         5765.59 |             59.35 |        314 |   1810395.26
        163 | Johnson, Elliott and Chapman Jacket    | Clothing    | 25861.60 | 10526.44 |        15335.16 |             59.30 |        304 |   4661888.64
         67 | Bennett, Bates and Thompson Phone      | Electronics | 45637.70 | 18604.69 |        27033.01 |             59.23 |        310 |   8380233.10
          7 | Smith, Frazier and Morrow Laptop       | Electronics | 46596.70 | 19007.08 |        27589.62 |             59.21 |        271 |   7476787.02
        481 | Williams-Garcia Non-Fiction            | Books       | 38731.09 | 15809.60 |        22921.49 |             59.18 |        332 |   7609934.68
        231 | David, Moore and Serrano Shirt         | Clothing    |  2390.58 |   976.91 |         1413.67 |             59.14 |        315 |    445306.05
        265 | Roy, Jackson and Schultz Mirror        | Home        | 29625.34 | 12150.98 |        17474.36 |             58.98 |        276 |   4822923.36
         49 | Good LLC Headphones                    | Electronics |   939.10 |   386.06 |          553.04 |             58.89 |        316 |    174760.64
        111 | Snyder, Garner and Davenport Laptop    | Electronics | 30120.38 | 12407.29 |        17713.09 |             58.81 |        283 |   5012804.47
        155 | Robinson-Walton Jacket                 | Clothing    | 39671.50 | 16371.86 |        23299.64 |             58.73 |        338 |   7875278.32

## Inventory Turnover Rate by Product
 product_id |             product_name             |  category   | current_stock | total_sold | turnover_ratio | inventory_status
------------+--------------------------------------+-------------+---------------+------------+----------------+------------------
        174 | Hogan, Harris and Crawford Shirt     | Clothing    |             3 |        344 |         114.67 | Fast Moving
        472 | Oconnell PLC Comic                   | Books       |             4 |        368 |          92.00 | Fast Moving
        255 | Sanders, Carney and Bonilla Chair    | Home        |             5 |        420 |          84.00 | Fast Moving
        181 | Smith and Sons Dress                 | Clothing    |            10 |        390 |          39.00 | Fast Moving
        371 | Allen and Sons Rug                   | Home        |            12 |        327 |          27.25 | Fast Moving
        179 | Bailey Inc Dress                     | Clothing    |            16 |        369 |          23.06 | Fast Moving
        483 | Torres-Smith Non-Fiction             | Books       |            16 |        360 |          22.50 | Fast Moving
        315 | Gill-Wiley Rug                       | Home        |            18 |        289 |          16.06 | Fast Moving
         32 | Wolfe-Shaw Laptop                    | Electronics |            23 |        368 |          16.00 | Fast Moving
        365 | Gonzalez, Ferguson and Morris Mirror | Home        |            31 |        333 |          10.74 | Fast Moving
         29 | Benson Ltd Laptop                    | Electronics |            38 |        387 |          10.18 | Fast Moving
         36 | Reyes Group Tablet                   | Electronics |            35 |        356 |          10.17 | Fast Moving
         16 | Perez-Clark Laptop                   | Electronics |            42 |        383 |           9.12 | Normal
         15 | Guerra and Sons Camera               | Electronics |            44 |        393 |           8.93 | Normal
        137 | Lawrence and Sons Shirt              | Clothing    |            43 |        378 |           8.79 | Normal
        343 | Jenkins LLC Table                    | Home        |            40 |        345 |           8.63 | Normal
        215 | English, Daniels and Harris Dress    | Clothing    |            38 |        305 |           8.03 | Normal
         48 | Mclaughlin Inc Tablet                | Electronics |            42 |        312 |           7.43 | Normal
        109 | Lindsey, Shelton and Rosales Laptop  | Electronics |            52 |        382 |           7.35 | Normal
        442 | Ward, Hess and Cox Non-Fiction       | Books       |            53 |        364 |           6.87 | Normal

## Supplier performance (delivery times, costs)
 supplier  | products_supplied | total_units_sold | avg_product_price | avg_supplier_cost | avg_profit_per_unit | avg_profit_margin_pct | total_orders | total_revenue_generated
-----------+-------------------+------------------+-------------------+-------------------+---------------------+-----------------------+--------------+-------------------------
 SupplierD |               101 |            31291 |          25701.84 |          14330.28 |            11371.55 |                 44.18 |        12025 |            804797848.97
 SupplierB |                99 |            30101 |          26009.99 |          14576.81 |            11433.18 |                 43.84 |        11675 |            781332010.62
 SupplierA |               102 |            30830 |          24550.71 |          13632.60 |            10918.11 |                 44.73 |        11888 |            757814989.90
 SupplierE |                95 |            29322 |          25423.66 |          13967.30 |            11456.36 |                 45.26 |        11382 |            744790786.87
 SupplierC |               103 |            31760 |          22730.07 |          12299.55 |            10430.52 |                 45.39 |        12122 |            722099400.37