from parse_data import data, stats

from jinja2 import Environment, FileSystemLoader

# Load the template from the current directory
env = Environment(loader=FileSystemLoader('.'))
template = env.get_template("template.html")

# Render the template with data
html_output = template.render(data=data, stats=stats)

# Save the generated HTML to a file
with open("report.html", "w", encoding="utf-8") as f:
    f.write(html_output)

print("Report generated: report.html")