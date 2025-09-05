import plotly.graph_objects as go
import numpy as np
import math

# Create the circular flow diagram
fig = go.Figure()

# Phase data with exact positioning
phases = {
    'ANALYZE': {'x': 0, 'y': 1, 'color': '#1FB8CD'},
    'MEASURE': {'x': 0.866, 'y': -0.5, 'color': '#DB4545'}, 
    'IMPROVE': {'x': -0.866, 'y': -0.5, 'color': '#2E8B57'}
}

# From the provided data, abbreviated to 15 char limit
phase_info = {
    'ANALYZE': {
        'activities': ['Define success', 'ID failure modes', 'Map user journey', 'Establish base', 'Align stakehold'],
        'deliverables': ['Success doc', 'Base measures', 'Risk assess', 'User personas']
    },
    'MEASURE': {
        'activities': ['Auto metrics', 'Human eval', 'Stat testing', 'Perform track', 'Data pipeline'],
        'deliverables': ['Eval metrics', 'Perform bench', 'Quality scores', 'Stat reports']
    },
    'IMPROVE': {
        'activities': ['Prompt eng iter', 'Model fine-tune', 'Arch improve', 'Data enhance', 'System optim'],
        'deliverables': ['Improved perf', 'Optim prompts', 'Enh architect', 'Better data']
    }
}

# Add main phase circles
for phase_name, phase_data in phases.items():
    fig.add_trace(go.Scatter(
        x=[phase_data['x']], 
        y=[phase_data['y']], 
        mode='markers+text',
        marker=dict(size=140, color=phase_data['color']),
        text=f"<b>{phase_name}</b>",
        textposition='middle center',
        textfont=dict(size=14, color='white', family='Arial Black'),
        name=phase_name,
        hovertemplate=f"<b>{phase_name} Phase</b><br><br>" + 
                     f"<b>Activities:</b><br>" + 
                     "<br>".join([f"• {act}" for act in phase_info[phase_name]['activities']]) +
                     f"<br><br><b>Deliverables:</b><br>" +
                     "<br>".join([f"• {del_}" for del_ in phase_info[phase_name]['deliverables']]) +
                     "<extra></extra>",
        showlegend=False
    ))

# Add connecting arrows with proper labels from data
connections = [
    {'from': 'ANALYZE', 'to': 'MEASURE', 'label': 'Requirements'},
    {'from': 'MEASURE', 'to': 'IMPROVE', 'label': 'Insights'},
    {'from': 'IMPROVE', 'to': 'ANALYZE', 'label': 'Results'}
]

for conn in connections:
    from_pos = phases[conn['from']]
    to_pos = phases[conn['to']]
    
    # Calculate start and end points on circle edges
    distance = math.sqrt((to_pos['x'] - from_pos['x'])**2 + (to_pos['y'] - from_pos['y'])**2)
    radius_offset = 0.12  # Adjust for circle radius
    
    start_x = from_pos['x'] + radius_offset * (to_pos['x'] - from_pos['x']) / distance
    start_y = from_pos['y'] + radius_offset * (to_pos['y'] - from_pos['y']) / distance
    end_x = to_pos['x'] - radius_offset * (to_pos['x'] - from_pos['x']) / distance  
    end_y = to_pos['y'] - radius_offset * (to_pos['y'] - from_pos['y']) / distance
    
    # Create curved path
    mid_x = (start_x + end_x) / 2
    mid_y = (start_y + end_y) / 2
    
    # Add curve offset
    perpendicular_x = -(end_y - start_y)
    perpendicular_y = end_x - start_x
    perpendicular_length = math.sqrt(perpendicular_x**2 + perpendicular_y**2)
    if perpendicular_length > 0:
        perpendicular_x /= perpendicular_length
        perpendicular_y /= perpendicular_length
    
    curve_offset = 0.2
    control_x = mid_x + curve_offset * perpendicular_x
    control_y = mid_y + curve_offset * perpendicular_y
    
    # Generate curve points
    t_values = np.linspace(0, 1, 30)
    x_curve = []
    y_curve = []
    
    for t in t_values:
        x = (1-t)**2 * start_x + 2*(1-t)*t * control_x + t**2 * end_x
        y = (1-t)**2 * start_y + 2*(1-t)*t * control_y + t**2 * end_y
        x_curve.append(x)
        y_curve.append(y)
    
    # Add curved arrow line
    fig.add_trace(go.Scatter(
        x=x_curve, y=y_curve,
        mode='lines',
        line=dict(color='#5D878F', width=4),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add arrowhead
    arrow_x, arrow_y = x_curve[-1], y_curve[-1]
    prev_x, prev_y = x_curve[-2], y_curve[-2]
    
    angle = math.atan2(arrow_y - prev_y, arrow_x - prev_x)
    arrow_len = 0.1
    arrow_angle = 0.4
    
    fig.add_shape(
        type="line",
        x0=arrow_x, y0=arrow_y,
        x1=arrow_x - arrow_len * math.cos(angle - arrow_angle),
        y1=arrow_y - arrow_len * math.sin(angle - arrow_angle),
        line=dict(color="#5D878F", width=4)
    )
    
    fig.add_shape(
        type="line",
        x0=arrow_x, y0=arrow_y,
        x1=arrow_x - arrow_len * math.cos(angle + arrow_angle),
        y1=arrow_y - arrow_len * math.sin(angle + arrow_angle),
        line=dict(color="#5D878F", width=4)
    )
    
    # Add arrow label at curve midpoint
    label_idx = len(x_curve) // 2
    fig.add_trace(go.Scatter(
        x=[x_curve[label_idx]], y=[y_curve[label_idx]],
        mode='text',
        text=f"<b>{conn['label']}</b>",
        textfont=dict(size=12, color='#5D878F'),
        textposition='middle center',
        showlegend=False,
        hoverinfo='skip'
    ))

# Add activities and deliverables in organized sections around each phase
text_sections = {
    'ANALYZE': {
        'activities_pos': {'x': 0, 'y': 1.5},
        'deliverables_pos': {'x': -0.6, 'y': 1.3}
    },
    'MEASURE': {
        'activities_pos': {'x': 1.3, 'y': -0.2},
        'deliverables_pos': {'x': 1.3, 'y': -0.8}
    },
    'IMPROVE': {
        'activities_pos': {'x': -1.3, 'y': -0.2}, 
        'deliverables_pos': {'x': -1.3, 'y': -0.8}
    }
}

for phase_name, positions in text_sections.items():
    color = phases[phase_name]['color']
    
    # Add activities header and list
    activities_text = "<br>".join([f"• {act}" for act in phase_info[phase_name]['activities']])
    fig.add_trace(go.Scatter(
        x=[positions['activities_pos']['x']], 
        y=[positions['activities_pos']['y']],
        mode='text',
        text=f"<b>Activities:</b><br>{activities_text}",
        textfont=dict(size=10, color=color),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add deliverables header and list  
    deliverables_text = "<br>".join([f"• {del_}" for del_ in phase_info[phase_name]['deliverables']])
    fig.add_trace(go.Scatter(
        x=[positions['deliverables_pos']['x']], 
        y=[positions['deliverables_pos']['y']],
        mode='text',
        text=f"<b>Deliverables:</b><br>{deliverables_text}",
        textfont=dict(size=10, color=color),
        showlegend=False,
        hoverinfo='skip'
    ))

# Update layout
fig.update_layout(
    title="AMI Cycle for LLM Evaluation",
    xaxis=dict(range=[-2.0, 2.0], showgrid=False, showticklabels=False, zeroline=False),
    yaxis=dict(range=[-1.4, 2.0], showgrid=False, showticklabels=False, zeroline=False),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Arial"),
)

# Remove axes and apply cliponaxis=False
fig.update_xaxes(visible=False)
fig.update_yaxes(visible=False)
fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image("ami_cycle_diagram.png", width=800, height=600, scale=2)