# Fulfillment-Pattern-tracking-System

# Purpose 
A single‑day time‑series study capturing fulfillment availability using the Kroger Product API. Tracks dynamic operational signals and structures them into a clean dataset for analysis.

# Process
-Wrote a Python class that send credentials and parameters to OAuth2 endpoint for authorization.  OAuth2 issues expiring token.

-Passed Token along with Auth headers, POST BODY parameters and a product API request for 'milk' the Kroger API product endpoint for authorization.

-Kroger API returned request in JSON format.

-Use Python's built-in json module to parse data. Extracted ItemID, size, stockLevel, curbside, delivery, in-store, shipToHome. 

-Imported csv library in Python. Wrote column header and row. Appended several rows of data into a table for analysis. 

-Uploaded final data into PowerBI for visualization.
<img src= "images/matrix-heatmap.png" alt="image of heatmap matrix visualization"/>

<img src= "images/chart-powerBI.png" alt="image of cluster column chart visualization"/>




# Challenges 
-Product API returned categorical data. 
* I was expecting for metrics such as stock level to use numerical data. But, stock level data is either HIGH or LOW. Other metrics such as curbside, delivery, in-store and shipToHome options are reported as 'TRUE' or 'FALSE'. Before processing the data for visualization, I had to use Power Query(PowerBI) to convert them to either 1 or 0 for proper analysis.  

-Product API request limitations.
* Only certain stores are mapped within the product API and unfortunately- the Kroger store I work at is not listed. I couldn't verify the validity of the stock level and fulfillment options. 

- Skills 
*This is one of the most technical projects I have ever worked on because I am not fluent in Python or API technology. To prepare for this project, I read articles to understand API concepts. I viewed several Python snippets from tutorials and used Copilot for debugging code.

# Conclusion 
- Although I chose a single day to collect data, I was able to see that fulfillment patterns are stable even for high-velocity products like a 1 gallon jug of milk.
 
# Tools Used
-Python
-Kroger Product API
-Copilot (Code Debugging/Productivity)
-PowerBI (Visualizations)


# Future Goals for Project
- Try a different product.
- Expand the poll time to 6 weeks.
- Create a bot. Schedule automated API calls and data collection. 
