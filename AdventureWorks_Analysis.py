import pyodbc
import pandas as pd
import matplotlib.pyplot as plt


server = 'localhost'
database = 'AdventureWorksLT2025'
driver = '{ODBC Driver 18 for SQL Server}'

connection_string = (
    f'DRIVER={driver};'
    f'SERVER={server};'
    f'DATABASE={database};'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
)


def execute_query(connection, query):

    cursor = connection.cursor()

    try:

        cursor.execute(query)
        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()
        df = pd.DataFrame(
            [tuple(row) for row in rows],
            columns=columns
        )

        return df

    finally:
        cursor.close()




connection = None

try:

    connection = pyodbc.connect(
        connection_string,
        timeout=5
    )

    print("Database connection established successfully!")



    database_query = """
        SELECT DB_NAME() AS DatabaseName;
    """

    database_df = execute_query(connection, database_query)

    print("\nConnected Database:")
    print(database_df.to_string(index=False))


    

    top_products_query = """

    SELECT TOP 10

        p.ProductID,
        p.Name AS ProductName,

        parent.Name AS MainCategory,
        pc.Name AS SubCategory,

        SUM(sod.OrderQty) AS TotalUnitsSold,

        COUNT(DISTINCT sod.SalesOrderID) AS TotalOrders,

        SUM(sod.LineTotal) AS TotalRevenue

    FROM SalesLT.SalesOrderDetail sod

    INNER JOIN SalesLT.Product p
        ON sod.ProductID = p.ProductID

    LEFT JOIN SalesLT.ProductCategory pc
        ON p.ProductCategoryID = pc.ProductCategoryID

    LEFT JOIN SalesLT.ProductCategory parent
        ON pc.ParentProductCategoryID = parent.ProductCategoryID

    GROUP BY

        p.ProductID,
        p.Name,
        parent.Name,
        pc.Name

    ORDER BY TotalRevenue DESC;

    """

    top_products_df = execute_query(
        connection,
        top_products_query
    )

    print("\nTop 10 Products by Revenue:")
    print(top_products_df.to_string(index=False))


    category_query = """

    SELECT

        COALESCE(parent.Name, pc.Name, 'Uncategorized')
            AS MainCategory,

        SUM(sod.LineTotal) AS TotalRevenue,

        SUM(sod.OrderQty) AS TotalUnitsSold,

        COUNT(DISTINCT sod.SalesOrderID) AS TotalOrders,

        COUNT(DISTINCT p.ProductID) AS UniqueProducts

    FROM SalesLT.SalesOrderDetail sod

    INNER JOIN SalesLT.Product p
        ON sod.ProductID = p.ProductID

    LEFT JOIN SalesLT.ProductCategory pc
        ON p.ProductCategoryID = pc.ProductCategoryID

    LEFT JOIN SalesLT.ProductCategory parent
        ON pc.ParentProductCategoryID = parent.ProductCategoryID

    GROUP BY
        COALESCE(parent.Name, pc.Name, 'Uncategorized')

    ORDER BY TotalRevenue DESC;

        """

    category_df = execute_query(
        connection,
        category_query
    )

    print("\nProduct Category Performance:")
    print(category_df.to_string(index=False))


    customer_query = """

    SELECT TOP 10

        c.CustomerID,

        CASE
            WHEN c.CompanyName IS NOT NULL
                THEN c.CompanyName
            ELSE CONCAT(c.FirstName, ' ', c.LastName)
        END AS CustomerName,

        COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

        SUM(d.OrderQty) AS TotalUnitsPurchased,

        SUM(d.LineTotal) AS TotalRevenue,

        CAST(
            SUM(d.LineTotal) /
            NULLIF(COUNT(DISTINCT h.SalesOrderID), 0)
            AS DECIMAL(18,2)
        ) AS AverageOrderValue

    FROM SalesLT.Customer c

    INNER JOIN SalesLT.SalesOrderHeader h
        ON c.CustomerID = h.CustomerID

    INNER JOIN SalesLT.SalesOrderDetail d
        ON h.SalesOrderID = d.SalesOrderID

    GROUP BY
        c.CustomerID,
        c.CompanyName,
        c.FirstName,
        c.LastName

    ORDER BY TotalRevenue DESC;

    """

    customer_df = execute_query(
        connection,
        customer_query
    )

    print("\nTop 10 Customers by Revenue:")
    print(customer_df.to_string(index=False))



    geographic_query = """

    SELECT TOP 10

        a.CountryRegion,
        a.StateProvince,
        a.City,

        COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

        COUNT(DISTINCT h.CustomerID) AS UniqueCustomers,

        SUM(d.OrderQty) AS TotalUnitsSold,

        SUM(d.LineTotal) AS TotalRevenue

    FROM SalesLT.SalesOrderHeader h

    INNER JOIN SalesLT.SalesOrderDetail d
        ON h.SalesOrderID = d.SalesOrderID

    LEFT JOIN SalesLT.Address a
        ON h.ShipToAddressID = a.AddressID

    GROUP BY
        a.CountryRegion,
        a.StateProvince,
        a.City

    ORDER BY TotalRevenue DESC;

    """

    geographic_df = execute_query(
        connection,
        geographic_query
    )

    print("\nTop 10 Locations by Revenue:")
    print(geographic_df.to_string(index=False))



    kpi_query = """

    SELECT

        COUNT(DISTINCT h.SalesOrderID) AS TotalOrders,

        COUNT(DISTINCT h.CustomerID) AS UniqueCustomers,

        COUNT(DISTINCT d.ProductID) AS ProductsSold,

        SUM(d.OrderQty) AS TotalUnitsSold,

        SUM(d.LineTotal) AS TotalRevenue,

        CAST(
            SUM(d.LineTotal) /
            NULLIF(COUNT(DISTINCT h.SalesOrderID), 0)
            AS DECIMAL(18,2)
        ) AS AverageOrderValue

    FROM SalesLT.SalesOrderHeader h

    INNER JOIN SalesLT.SalesOrderDetail d
        ON h.SalesOrderID = d.SalesOrderID;

    """

    kpi_df = execute_query(
        connection,
        kpi_query
    )

    print("\nOverall Sales KPIs:")
    print(kpi_df.to_string(index=False))

    # Data Quality Check

    revenue_check_query = """

    SELECT

        (SELECT SUM(SubTotal)
         FROM SalesLT.SalesOrderHeader) AS HeaderSubTotal,

        (SELECT SUM(LineTotal)
         FROM SalesLT.SalesOrderDetail) AS DetailRevenue,

        (SELECT SUM(SubTotal)
         FROM SalesLT.SalesOrderHeader)
        -
        (SELECT SUM(LineTotal)
         FROM SalesLT.SalesOrderDetail) AS Difference;

    """

    revenue_check_df = execute_query(
        connection,
        revenue_check_query
    )

    print("\nRevenue Reconciliation Check:")
    print(revenue_check_df.to_string(index=False))



    analysis_datasets = {
        'Top Products': top_products_df,
        'Product Categories': category_df,
        'Customers': customer_df,
        'Geographic Sales': geographic_df,
        'Overall KPIs': kpi_df
    }

    quality_report = []

    for dataset_name, df in analysis_datasets.items():

        quality_report.append({

            'Dataset': dataset_name,
            'Rows': len(df),
            'Columns': len(df.columns),
            'Missing Values': df.isnull().sum().sum(),
            'Duplicate Rows': df.duplicated().sum()

        })

        missing_columns = df.isnull().sum()
        missing_columns = missing_columns[missing_columns > 0]

        if not missing_columns.empty:

            print(f"\nMissing Values in {dataset_name}:")
            print(missing_columns)

    quality_report_df = pd.DataFrame(quality_report)

    print("\nData Quality Report:")
    print(quality_report_df.to_string(index=False))

    # Data Cleaning

    for df in analysis_datasets.values():

        for column in df.select_dtypes(include=['str']).columns:

            df[column] = df[column].map(
                lambda value: value.strip()
                if isinstance(value, str)
                else value
            )

            df[column] = df[column].replace('', pd.NA)


    numeric_columns = {

        'Top Products': [
            'ProductID',
            'TotalUnitsSold',
            'TotalOrders',
            'TotalRevenue'
        ],

        'Product Categories': [
            'TotalRevenue',
            'TotalUnitsSold',
            'TotalOrders',
            'UniqueProducts'
        ],

        'Customers': [
            'CustomerID',
            'TotalOrders',
            'TotalUnitsPurchased',
            'TotalRevenue',
            'AverageOrderValue'
        ],

        'Geographic Sales': [
            'TotalOrders',
            'UniqueCustomers',
            'TotalUnitsSold',
            'TotalRevenue'
        ],

        'Overall KPIs': [
            'TotalOrders',
            'UniqueCustomers',
            'ProductsSold',
            'TotalUnitsSold',
            'TotalRevenue',
            'AverageOrderValue'
        ]

    }


    for dataset_name, columns in numeric_columns.items():

        df = analysis_datasets[dataset_name]

        for column in columns:

            df[column] = pd.to_numeric(
                df[column],
                errors='coerce'
            )



    geographic_columns = [
        'CountryRegion',
        'StateProvince',
        'City'
    ]

    for column in geographic_columns:

        geographic_df[column] = geographic_df[column].fillna('Unknown')


    print("\nBasic Data Cleaning completed successfully!")


    cleaning_report = []

    for dataset_name, df in analysis_datasets.items():

        cleaning_report.append({

            'Dataset': dataset_name,
            'Remaining Missing Values': df.isnull().sum().sum(),
            'Duplicate Rows': df.duplicated().sum()

        })

    cleaning_report_df = pd.DataFrame(cleaning_report)

    print("\nData Quality After Cleaning:")
    print(cleaning_report_df.to_string(index=False))


 # Visualization 1 : Top 10 Products by Revenue

    top_products_plot = top_products_df.sort_values(
        by='TotalRevenue',
        ascending=True
    )

   
    fig, ax = plt.subplots(figsize=(12, 7))

    
    bars = ax.barh(
        top_products_plot['ProductName'],
        top_products_plot['TotalRevenue']
    )

    
    ax.set_title(
        'Top 10 Products by Revenue',
        fontsize=16,
        fontweight='bold',
        pad=15
    )

    ax.set_xlabel('Total Revenue', fontsize=12)
    ax.set_ylabel('Product Name', fontsize=12)

    
    for bar in bars:

        revenue = bar.get_width()

        ax.annotate(
            f'{revenue:,.0f}',
            xy=(
                revenue,
                bar.get_y() + bar.get_height() / 2
            ),
            xytext=(5, 0),
            textcoords='offset points',
            va='center',
            fontsize=9
        )


    ax.set_xlim(
        0,
        top_products_plot['TotalRevenue'].max() * 1.15
    )

    ax.grid(axis='x', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    plt.tight_layout()

    
    plt.show()


   # Visualization 2: Revenue by Product Category

    category_plot = category_df.sort_values(
        by='TotalRevenue',
        ascending=True
    ).copy()

    
    total_revenue = category_plot['TotalRevenue'].sum()

    category_plot['RevenuePercentage'] = (
        category_plot['TotalRevenue'] / total_revenue
    ) * 100

   
    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.barh(
        category_plot['MainCategory'],
        category_plot['TotalRevenue']
    )

    
    ax.set_title(
        'Revenue by Product Category',
        fontsize=16,
        fontweight='bold',
        pad=15
    )

    ax.set_xlabel('Total Revenue', fontsize=12)
    ax.set_ylabel('Product Category', fontsize=12)

    
    for bar, percentage in zip(
        bars,
        category_plot['RevenuePercentage']
    ):

        revenue = bar.get_width()

        ax.annotate(
            f'{revenue:,.0f} ({percentage:.1f}%)',
            xy=(
                revenue,
                bar.get_y() + bar.get_height() / 2
            ),
            xytext=(5, 0),
            textcoords='offset points',
            va='center',
            fontsize=10
        )

    ax.set_xlim(0, total_revenue * 1.22)

    ax.grid(axis='x', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()

    # Visualization 3: Customer Purchase Behavior - Donut Chart
     
    top_10_revenue = customer_df['TotalRevenue'].sum()

    total_revenue = kpi_df.loc[0, 'TotalRevenue']

    other_customers_revenue = total_revenue - top_10_revenue

    revenue_values = [
        top_10_revenue,
        other_customers_revenue
    ]

    customer_labels = [
        'Top 10 Customers',
        'Other Customers'
    ]

    
    top_10_percentage = (
        top_10_revenue / total_revenue
    ) * 100

    
    fig, ax = plt.subplots(figsize=(9, 7))

    wedges, texts, autotexts = ax.pie(
        revenue_values,
        labels=customer_labels,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=0.78,
        wedgeprops={
            'width': 0.42,
            'edgecolor': 'white'
        }
    )


    ax.text(
        0,
        0,
        f'Total Revenue\n{total_revenue:,.0f}',
        ha='center',
        va='center',
        fontsize=13,
        fontweight='bold'
    )

    ax.set_title(
        'Top 10 Customers Contribution to Total Revenue',
        fontsize=15,
        fontweight='bold',
        pad=20
    )

    ax.axis('equal')

    plt.tight_layout()
    plt.show()


# Visualization 4: Customer Purchase Behavior - Lollipop Chart

    customer_plot = customer_df.sort_values(
        by='TotalRevenue',
        ascending=True
    ).copy()

    customer_plot['RevenueContributionPct'] = (
        customer_plot['TotalRevenue'] / total_revenue
    ) * 100

    fig, ax = plt.subplots(figsize=(12, 7))

    positions = range(len(customer_plot))

    ax.hlines(
        y=positions,
        xmin=0,
        xmax=customer_plot['RevenueContributionPct'],
        linewidth=2
    )

    ax.scatter(
        customer_plot['RevenueContributionPct'],
        positions,
        s=90
    )

    ax.set_yticks(positions)
    ax.set_yticklabels(customer_plot['CustomerName'])

    for y, (_, row) in enumerate(customer_plot.iterrows()):

        ax.annotate(
            f"{row['RevenueContributionPct']:.1f}%",
            (row['RevenueContributionPct'], y),
            xytext=(7, 0),
            textcoords='offset points',
            va='center',
            fontsize=9
        )

    ax.set_title(
        'Individual Customer Revenue Contribution',
        fontsize=15,
        fontweight='bold',
        pad=15
    )

    ax.set_xlabel(
        'Contribution to Total Revenue (%)',
        fontsize=11
    )

    ax.set_ylabel(
        'Customer',
        fontsize=11
    )

    ax.set_xlim(
        0,
        customer_plot['RevenueContributionPct'].max() * 1.2
    )

    ax.grid(axis='x', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()

    # Visualization 5: Geographic Sales Performance

    from matplotlib.patches import Patch

    geographic_plot = geographic_df.sort_values(
        by='TotalRevenue',
        ascending=False
    ).copy()

    countries = geographic_plot['CountryRegion'].unique()

    cmap = plt.get_cmap('tab10')

    country_colors = {
        country: cmap(i)
        for i, country in enumerate(countries)
    }

    bar_colors = geographic_plot['CountryRegion'].map(
        country_colors
    )

    fig, ax = plt.subplots(figsize=(14, 7))

    positions = range(len(geographic_plot))

    bars = ax.bar(
        positions,
        geographic_plot['TotalRevenue'],
        color=bar_colors,
        width=0.65
    )

    for bar in bars:

        revenue = bar.get_height()

        ax.annotate(
            f'{revenue:,.0f}',
            xy=(
                bar.get_x() + bar.get_width() / 2,
                revenue
            ),
            xytext=(0, 5),
            textcoords='offset points',
            ha='center',
            fontsize=8
        )

    location_labels = [
        f"{row['City']}\n{row['CountryRegion']}"
        for _, row in geographic_plot.iterrows()
    ]

    ax.set_xticks(list(positions))
    ax.set_xticklabels(
        location_labels,
        rotation=30,
        ha='right',
        fontsize=9
    )

    legend_handles = [
        Patch(
            facecolor=country_colors[country],
            label=country
        )
        for country in countries
    ]

    ax.legend(
        handles=legend_handles,
        title='Country',
        loc='upper right'
    )

    ax.set_title(
        'Top 10 Cities by Sales Revenue',
        fontsize=16,
        fontweight='bold',
        pad=20
    )

    ax.set_xlabel('City / Country', fontsize=11)
    ax.set_ylabel('Total Revenue', fontsize=11)

    ax.set_ylim(
        0,
        geographic_plot['TotalRevenue'].max() * 1.18
    )

    ax.grid(
        axis='y',
        linestyle='--',
        alpha=0.4
    )

    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()

    # Visualization 6: Overall Sales KPI Dashboard

    kpi_values = kpi_df.iloc[0]

    kpis = [

        ('Total Revenue',
         f"{kpi_values['TotalRevenue']:,.2f}"),

        ('Total Orders',
         f"{int(kpi_values['TotalOrders']):,}"),

        ('Unique Customers',
         f"{int(kpi_values['UniqueCustomers']):,}"),

        ('Products Sold',
         f"{int(kpi_values['ProductsSold']):,}"),

        ('Total Units Sold',
         f"{int(kpi_values['TotalUnitsSold']):,}"),

        ('Average Revenue per Order',
         f"{kpi_values['AverageOrderValue']:,.2f}")

    ]

    fig, axes = plt.subplots(
        2,
        3,
        figsize=(14, 8)
    )

    fig.suptitle(
        'AdventureWorks Sales Performance Dashboard',
        fontsize=19,
        fontweight='bold',
        y=0.97
    )

    for ax, (title, value) in zip(axes.flat, kpis):

        ax.set_facecolor('#F2F5F9')

        ax.text(
            0.5,
            0.62,
            value,
            ha='center',
            va='center',
            fontsize=21,
            fontweight='bold',
            color='#24527A'
        )

        ax.text(
            0.5,
            0.30,
            title,
            ha='center',
            va='center',
            fontsize=12,
            color='#526477'
        )

        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_color('#D9E2EC')
            spine.set_linewidth(1.2)

        ax.set_xticks([])
        ax.set_yticks([])

    fig.text(
        0.5,
        0.035,
        'Revenue is calculated using SalesOrderDetail.LineTotal.',
        ha='center',
        fontsize=10,
        color='#526477'
    )

    plt.tight_layout(rect=[0, 0.07, 1, 0.92])

    plt.show()

except pyodbc.Error as error:

    print("Database operation failed!")
    print(error)


except Exception as error:

    print("An unexpected error occurred!")
    print(error)


finally:

    if connection is not None:
        connection.close()
        print("\nDatabase connection closed.")