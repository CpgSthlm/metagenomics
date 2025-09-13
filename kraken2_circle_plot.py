import plotly.graph_objects as go
from sys import argv
import random
import math
import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
import numpy as np

#
def log_normalize(nums):
    nums = np.array(nums, dtype=float)
    return np.log2(nums + 1).tolist()




# Function to generate random points within a circle
def generate_random_points_within_circle(radius, num_points):
	points = []
	for _ in range(num_points):
		# Generate random radius and angle
		r = radius * math.sqrt(random.random())
		theta = random.uniform(0, 2*math.pi)
		# Convert polar coordinates to cartesian coordinates
		x = r * math.cos(theta)
		y = r * math.sin(theta)
		points.append((x, y))
	return points


def random_point_in_circle(radius=1.0, center=(0, 0)):
    # random radius must be sqrt-distributed to be uniform
    r = radius * math.sqrt(random.random())
    theta = random.uniform(0, 2*math.pi)
    x = center[0] + r * math.cos(theta)
    y = center[1] + r * math.sin(theta)
    return x, y

# # Example
# print(random_point_in_circle(10, (5, 5)))


column_dictionary = {"percent":0,"reads":1,"total_kmers":3,"unique_kmers":4}

taxonomy_dictionary = {}

#user inputs
group_filter = "S"
plotted_data = "unique_kmers"


values = []
names = []
family_list = []
data_dictionary = {}


with open(argv[1]) as f1:
	for line in f1:
		data = line.strip().split('\t')
		data = [i.lstrip() for i in data if i]
		taxonomy = data[5]
		if taxonomy == "F":
			family = data[-1].replace(" ","_")
		if group_filter == data[5]:
			column = column_dictionary[plotted_data]
			if float(data[column]) > 1:

				species_name = data[-1].replace(" ","_")

				names.append(species_name)
				taxonomy_dictionary[species_name] = family
				data_dictionary[species_name] = float(data[column])

reverse_taxonomy_dictionary = {}
for species_name,family in taxonomy_dictionary.items():
	if family not in reverse_taxonomy_dictionary:
		reverse_taxonomy_dictionary[family] = [species_name]
	else:
		reverse_taxonomy_dictionary[family].append(species_name)


family_list = list(set(taxonomy_dictionary.values()))
family_labels = []
family_labelx = []
family_labely = []
circle_radius = 10

final_value_list = []
final_name_list = []
x_points, y_points = [],[]
for i in family_list:

	values = []
	names = []
	species_in_family = reverse_taxonomy_dictionary[i]
	species_in_family = sorted(species_in_family, key=lambda s: data_dictionary[s], reverse=False)
	for species in species_in_family:

		values.append(data_dictionary[species])
		names.append(species)
		final_value_list.append(data_dictionary[species])
		final_name_list.append(species)
		num_points = len(values)

		# Generate random points within the circle
	random_points = generate_random_points_within_circle(circle_radius, num_points)
	random_circle_center_point = random_point_in_circle(200,(0,0))
	family_labelx.append(random_circle_center_point[0])
	family_labely.append(random_circle_center_point[1])
	family_labels.append(i)
	for point in random_points:
		x_points.append(point[0] + random_circle_center_point[0])
		y_points.append(point[1] + random_circle_center_point[1])


#final_value_list = log_normalize(final_value_list)
#print(final_value_list[0:100])
# Create a scatter plot
# Combine into custom hover text
hover_labels = [f"{n}<br>Value: {v}" for n, v in zip(final_name_list, final_value_list)]

# Create figure
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=x_points,
    y=y_points,
    mode='markers',
    marker=dict(
        size=[i*1 for i in log_normalize(final_value_list)],  # circle sizes
		#size = [i/200 for i in final_value_list],
        color=final_value_list,       # color by value
        colorscale="Spectral_r",         # choose heatmap scheme (e.g. Viridis, Plasma, Cividis, Hot, etc.)
        showscale=True,               # show colorbar
        opacity=0.9,
        line=dict(width=0.5, color="white")
    ),
    hovertext=hover_labels,
    hoverinfo="text",
	showlegend=False
))



# Add family labels
fig.add_trace(go.Scatter(
    x=family_labelx,
    y=family_labely,
    mode="text",
    text=family_labels,
    textposition="middle center",
    textfont=dict(size=8, color="black"),
    hoverinfo="skip",   # don’t show hover for labels
	showlegend=False
))
# Layout settings
fig.update_layout(
    width=800,
    height=800,
    font=dict(size=14),
    plot_bgcolor="white",   # white background inside plot
    paper_bgcolor="white",  # white background outside plot
    xaxis=dict(
        visible=False,      # hide x-axis completely
        showgrid=False,     # no gridlines
        zeroline=False      # no zero line
    ),
    yaxis=dict(
        visible=False,      # hide y-axis completely
        showgrid=False,
        zeroline=False
    )
)
fig.show()