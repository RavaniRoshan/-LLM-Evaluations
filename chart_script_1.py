import plotly.graph_objects as go
import plotly.io as pio

# Data structure
data = {
  "metric_categories": [
    {
      "category": "Reference-Based",
      "description": "Compare vs gold standard",
      "metrics": [
        {"name": "BLEU", "description": "Precision n-gram"},
        {"name": "ROUGE", "description": "Recall summary"},  
        {"name": "METEOR", "description": "Synonym aware"},
        {"name": "BERTScore", "description": "Semantic sim"}
      ]
    },
    {
      "category": "Reference-Free", 
      "description": "Assess w/o ground truth",
      "metrics": [
        {"name": "Perplexity", "description": "LM confidence"},
        {"name": "Coherence", "description": "Logic flow"},
        {"name": "Fluency", "description": "Grammar"},
        {"name": "Diversity", "description": "Vocab rich"}
      ]
    },
    {
      "category": "Task-Specific",
      "description": "Specialized apps", 
      "metrics": [
        {"name": "Exact Match", "description": "Binary correct"},
        {"name": "F1 Score", "description": "Token overlap"},
        {"name": "Pass@k", "description": "Success rate"},
        {"name": "Fact Consist", "description": "Source align"}
      ]
    },
    {
      "category": "Human-Aligned",
      "description": "Human judgment",
      "metrics": [
        {"name": "Helpfulness", "description": "User utility"},
        {"name": "Harmlessness", "description": "Avoid harm"},
        {"name": "Honesty", "description": "Truthful"},
        {"name": "User Satisfac", "description": "Experience"}
      ]
    }
  ]
}

# Brand colors
colors = ["#1FB8CD", "#DB4545", "#2E8B57", "#5D878F"]

# Create structured tree layout
fig = go.Figure()

# Root node
root_x, root_y = 0, 4
node_x = [root_x]
node_y = [root_y]
node_text = ["LLM Eval<br>Metrics"]
node_colors = ["#13343B"]
node_sizes = [40]
hover_text = ["LLM Evaluation Metrics"]

# Category positions - spread horizontally
cat_y = 2
cat_spacing = 6
start_x = -9

edge_x = []
edge_y = []

# Add categories and their metrics
for i, cat in enumerate(data["metric_categories"]):
    cat_x = start_x + (i * cat_spacing)
    
    # Add category node
    node_x.append(cat_x)
    node_y.append(cat_y)
    node_text.append(cat["category"])
    node_colors.append(colors[i])
    node_sizes.append(30)
    hover_text.append(f"{cat['category']}<br>{cat['description']}")
    
    # Add edge from root to category
    edge_x.extend([root_x, cat_x, None])
    edge_y.extend([root_y, cat_y, None])
    
    # Add metrics vertically below category
    metric_y_start = 0
    metric_spacing = -1.2
    
    for j, metric in enumerate(cat["metrics"]):
        metric_x = cat_x
        metric_y = metric_y_start + (j * metric_spacing)
        
        # Shorten metric names if needed
        metric_name = metric["name"]
        if len(metric_name) > 12:
            if metric_name == "Exact Match":
                metric_name = "ExactMatch"
            elif metric_name == "User Satisfac":
                metric_name = "UserSatis"
            elif metric_name == "Fact Consist":
                metric_name = "FactConsis"
        
        node_x.append(metric_x)
        node_y.append(metric_y)
        node_text.append(metric_name)
        node_colors.append(colors[i])
        node_sizes.append(20)
        hover_text.append(f"{metric['name']}<br>{metric['description']}")
        
        # Add edge from category to metric
        edge_x.extend([cat_x, metric_x, None])
        edge_y.extend([cat_y, metric_y, None])

# Add edges first (so they appear behind nodes)
fig.add_trace(go.Scatter(
    x=edge_x, y=edge_y,
    mode='lines',
    line=dict(width=3, color='#666666'),
    hoverinfo='none',
    showlegend=False
))

# Add nodes
fig.add_trace(go.Scatter(
    x=node_x, y=node_y,
    mode='markers+text',
    marker=dict(
        size=node_sizes,
        color=node_colors,
        line=dict(width=3, color='white')
    ),
    text=node_text,
    textposition="middle center",
    textfont=dict(size=11, color='white', family="Arial Black"),
    hovertext=hover_text,
    hovertemplate='%{hovertext}<extra></extra>',
    showlegend=False
))

# Create legend with color boxes
legend_data = [
    {"name": "Ref-Based", "color": "#1FB8CD"},
    {"name": "Ref-Free", "color": "#DB4545"}, 
    {"name": "Task-Spec", "color": "#2E8B57"},
    {"name": "Human-Align", "color": "#5D878F"}
]

# Add legend as separate scatter traces
for i, item in enumerate(legend_data):
    fig.add_trace(go.Scatter(
        x=[12], y=[3-i*0.5],
        mode='markers+text',
        marker=dict(size=20, color=item["color"], line=dict(width=2, color='white')),
        text=item["name"],
        textposition="middle right",
        textfont=dict(size=12, color='black'),
        showlegend=False,
        hoverinfo='none'
    ))

fig.update_layout(
    title="LLM Evaluation Metrics Hierarchy",
    showlegend=False,
    xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-12, 16]),
    yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-6, 5]),
    plot_bgcolor='white',
    paper_bgcolor='white'
)

fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image("llm_metrics_hierarchy.png", width=900, height=600)
fig.show()