$ErrorActionPreference = "Stop"

Set-StrictMode -Version Latest

$numCustomers = 80
$numProducts = 60
$numOrders = 90
$minOrderItems = 1
$maxOrderItems = 5
$numReviews = 100

$firstNames = @(
    "Aarav","Liam","Noah","Olivia","Emma","Sophia","Mia","Isabella","Ethan","Mason",
    "Lucas","Elijah","Amelia","Harper","Evelyn","Abigail","Henry","Sebastian","Jack","Daniel"
)

$lastNames = @(
    "Patel","Smith","Johnson","Williams","Brown","Jones","Garcia","Martinez","Davis","Lopez",
    "Miller","Wilson","Taylor","Anderson","Thomas","Moore","Clark","Hall","Allen","Young"
)

$countries = @(
    "United States","Canada","United Kingdom","Germany","France",
    "Australia","India","Brazil","Japan","South Africa"
)

$productCatalog = @{
    "Electronics" = @(
        @{ Name = "Wireless Earbuds"; Price = 89.99 },
        @{ Name = "Smartphone Stand"; Price = 24.5 },
        @{ Name = "Portable Charger"; Price = 39.0 },
        @{ Name = "Smartwatch"; Price = 199.99 },
        @{ Name = "Bluetooth Speaker"; Price = 79.5 },
        @{ Name = "Noise Cancelling Headphones"; Price = 249.99 },
        @{ Name = "USB-C Hub"; Price = 54.99 }
    )
    "Home" = @(
        @{ Name = "Aroma Diffuser"; Price = 34.99 },
        @{ Name = "Weighted Blanket"; Price = 119.0 },
        @{ Name = "Air Purifier"; Price = 159.99 },
        @{ Name = "Robot Vacuum"; Price = 299.99 },
        @{ Name = "LED Floor Lamp"; Price = 89.0 }
    )
    "Outdoors" = @(
        @{ Name = "Insulated Water Bottle"; Price = 29.99 },
        @{ Name = "Camping Lantern"; Price = 44.5 },
        @{ Name = "Hiking Backpack"; Price = 129.99 },
        @{ Name = "Portable Grill"; Price = 189.99 },
        @{ Name = "Foldable Chair"; Price = 59.99 }
    )
    "Beauty" = @(
        @{ Name = "Vitamin C Serum"; Price = 49.5 },
        @{ Name = "Moisturizing Cream"; Price = 38.99 },
        @{ Name = "Hair Styling Kit"; Price = 74.99 },
        @{ Name = "Facial Cleansing Brush"; Price = 69.99 }
    )
    "Sports" = @(
        @{ Name = "Yoga Mat"; Price = 32.0 },
        @{ Name = "Resistance Bands Set"; Price = 27.5 },
        @{ Name = "Adjustable Dumbbells"; Price = 249.0 },
        @{ Name = "Cycling Helmet"; Price = 95.0 },
        @{ Name = "Tennis Racket"; Price = 129.0 }
    )
}

$reviewComments = @(
    "Exceeded my expectations, great quality.",
    "Works well but shipping was a bit slow.",
    "Love this product! Highly recommend.",
    "Decent value for the price.",
    "I use it every day and it never disappoints.",
    "Packaging could be better but product is solid.",
    "Customer service was helpful with my questions.",
    "It looks great and performs as described.",
    "Not perfect, yet still satisfied overall.",
    "Gave it as a gift and they loved it."
)

function Get-RandomEmail($first, $last) {
    $domains = @("example.com","mail.com","shopper.net","ecommerce.io")
    $suffix = Get-Random -Minimum 1 -Maximum 999
    return "$($first.ToLower()).$($last.ToLower())$suffix@$((Get-Random $domains))"
}

$customers = for ($i = 1; $i -le $numCustomers; $i++) {
    $first = Get-Random $firstNames
    $last = Get-Random $lastNames
    [pscustomobject]@{
        customer_id = "C{0:D4}" -f $i
        name        = "$first $last"
        email       = Get-RandomEmail -first $first -last $last
        country     = Get-Random $countries
    }
}

$products = @()
$productId = 1
while ($products.Count -lt $numProducts) {
    foreach ($category in $productCatalog.Keys) {
        foreach ($item in $productCatalog[$category]) {
            if ($products.Count -ge $numProducts) { break }
            $priceAdjustment = Get-Random -Minimum (-500) -Maximum 1000
            $adjustedPrice = [math]::Round($item.Price + ($priceAdjustment / 100.0), 2)
            $products += [pscustomobject]@{
                product_id = "P{0:D4}" -f $productId
                name       = $item.Name
                category   = $category
                price      = $adjustedPrice
            }
            $productId++
        }
    }
}

$orders = for ($i = 1; $i -le $numOrders; $i++) {
    $customer = Get-Random $customers
    $daysAgo = Get-Random -Minimum 0 -Maximum 365
    [pscustomobject]@{
        order_id     = "O{0:D5}" -f $i
        customer_id  = $customer.customer_id
        order_date   = (Get-Date).AddDays(-$daysAgo).ToString("yyyy-MM-dd")
        total_amount = 0.0
    }
}

$orderTotals = @{}
$orderItems = @()
$orderItemId = 1

foreach ($order in $orders) {
    $orderTotals[$order.order_id] = 0.0
    $itemsCount = Get-Random -Minimum $minOrderItems -Maximum ($maxOrderItems + 1)
    $productSelection = Get-Random -InputObject $products -Count $itemsCount
    foreach ($product in $productSelection) {
        $qty = Get-Random -Minimum 1 -Maximum 6
        $subtotal = [math]::Round($product.price * $qty, 2)
        $orderTotals[$order.order_id] += $subtotal
        $orderItems += [pscustomobject]@{
            order_item_id = "OI{0:D5}" -f $orderItemId
            order_id      = $order.order_id
            product_id    = $product.product_id
            quantity      = $qty
            subtotal      = $subtotal
        }
        $orderItemId++
    }
}

foreach ($order in $orders) {
    $order.total_amount = [math]::Round($orderTotals[$order.order_id], 2)
}

$reviewPairs = [System.Collections.Generic.HashSet[string]]::new()
$reviews = @()
$reviewId = 1

while ($reviews.Count -lt $numReviews) {
    $customer = Get-Random $customers
    $product = Get-Random $products
    $pairKey = "$($customer.customer_id)-$($product.product_id)"
    if ($reviewPairs.Add($pairKey)) {
        $reviews += [pscustomobject]@{
            review_id   = "R{0:D5}" -f $reviewId
            customer_id = $customer.customer_id
            product_id  = $product.product_id
            rating      = Get-Random -Minimum 3 -Maximum 6
            review_text = Get-Random $reviewComments
        }
        $reviewId++
    }
}

$customers | Export-Csv -Path "customers.csv" -NoTypeInformation -Encoding UTF8
$products | Export-Csv -Path "products.csv" -NoTypeInformation -Encoding UTF8
$orders | Export-Csv -Path "orders.csv" -NoTypeInformation -Encoding UTF8
$orderItems | Export-Csv -Path "order_items.csv" -NoTypeInformation -Encoding UTF8
$reviews | Export-Csv -Path "reviews.csv" -NoTypeInformation -Encoding UTF8

Write-Host "CSV datasets generated successfully."

