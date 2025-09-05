import plotly.graph_objects as go

# Create a comprehensive flowchart
fig = go.Figure()

# Brand colors for each level
colors = ['#1FB8CD', '#DB4545', '#2E8B57']

# Level data with abbreviated text to meet 15 character limits
levels_data = [
    {
        'title': 'Level 1',
        'subtitle': 'Unit Tests',
        'methods': ['Constraint Chk', 'Format Valid', 'Quality Gates', 'Regression Test'],
        'chars': ['Fast', 'Automated', 'Low Cost', 'High Volume'],
        'output': 'Pass/Fail',
        'color': colors[0]
    },
    {
        'title': 'Level 2', 
        'subtitle': 'Human & Model',
        'methods': ['Human Assess', 'Model Judge', 'Alignment', 'Multi-dim Score'],
        'chars': ['Mod Speed', 'Semi-Auto', 'Med Cost', 'Quality Focus'],
        'output': 'Quality Scores',
        'color': colors[1]
    },
    {
        'title': 'Level 3',
        'subtitle': 'A/B Testing',
        'methods': ['Stat Testing', 'User Behavior', 'Business Impact', 'Long-term Mon'],
        'chars': ['Slow', 'Manual Setup', 'High Cost', 'Real Validation'],
        'output': 'Business Met',
        'color': colors[2]
    }
]

# Create horizontally aligned boxes for each level
box_width = 0.8
box_height = 1.2
y_center = 2

for i, level in enumerate(levels_data):
    x_pos = i * 2.5 + 1  # Horizontal spacing
    
    # Main level box
    fig.add_shape(
        type="rect",
        x0=x_pos-box_width/2, y0=y_center-box_height/2,
        x1=x_pos+box_width/2, y1=y_center+box_height/2,
        fillcolor=level['color'],
        opacity=0.2,
        line=dict(color=level['color'], width=3)
    )
    
    # Level title and subtitle
    fig.add_annotation(
        x=x_pos, y=y_center+0.4,
        text=f"<b>{level['title']}</b><br>{level['subtitle']}",
        showarrow=False,
        font=dict(size=14, color=level['color']),
        align='center'
    )
    
    # Methods (all 4 methods)
    methods_text = '<br>'.join([f"• {method}" for method in level['methods']])
    fig.add_annotation(
        x=x_pos, y=y_center,
        text=methods_text,
        showarrow=False,
        font=dict(size=11),
        align='center'
    )
    
    # Output
    fig.add_annotation(
        x=x_pos, y=y_center-0.35,
        text=f"→ {level['output']}",
        showarrow=False,
        font=dict(size=10, color='gray'),
        align='center'
    )

# Add large progression arrows between levels
for i in range(2):
    start_x = i * 2.5 + 1.4
    end_x = (i + 1) * 2.5 + 0.6
    
    fig.add_annotation(
        x=end_x, y=y_center,
        ax=start_x, ay=y_center,
        xref='x', yref='y',
        axref='x', ayref='y',
        arrowhead=3, arrowsize=2, arrowwidth=4,
        arrowcolor='#5D878F',
        showarrow=True
    )

# Add characteristics summary below each level
for i, level in enumerate(levels_data):
    x_pos = i * 2.5 + 1
    
    # Characteristics box
    fig.add_shape(
        type="rect",
        x0=x_pos-box_width/2, y0=0.3,
        x1=x_pos+box_width/2, y1=0.8,
        fillcolor='white',
        opacity=0.8,
        line=dict(color='lightgray', width=1)
    )
    
    chars_text = '<br>'.join([f"• {char}" for char in level['chars']])
    fig.add_annotation(
        x=x_pos, y=0.55,
        text=chars_text,
        showarrow=False,
        font=dict(size=10, color='darkgray'),
        align='center'
    )

# Add feedback loop arrow (curved back from Level 3 to Level 1)
fig.add_annotation(
    x=1, y=0.1,
    ax=5, ay=0.1,
    xref='x', yref='y',
    axref='x', ayref='y',
    arrowhead=2, arrowsize=1.5, arrowwidth=3,
    arrowcolor='#D2BA4C',
    showarrow=True
)

fig.add_annotation(
    x=3, y=-0.1,
    text="Feedback Loop",
    showarrow=False,
    font=dict(size=11, color='#D2BA4C'),
    align='center'
)

# Add title and summary
fig.add_annotation(
    x=3, y=3.2,
    text="Progression: Fast/Low Cost → Quality Focus → Real-world Impact",
    showarrow=False,
    font=dict(size=12, color='gray'),
    align='center'
)

# Update layout
fig.update_layout(
    title="3-Level LLM Eval Framework",
    xaxis=dict(
        range=[-0.5, 6.5],
        showgrid=False,
        showticklabels=False,
        zeroline=False
    ),
    yaxis=dict(
        range=[-0.5, 3.5],
        showgrid=False,
        showticklabels=False,
        zeroline=False
    ),
    showlegend=False,
    plot_bgcolor='white'
)

fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image("llm_evaluation_framework.png")