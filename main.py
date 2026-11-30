from collections import deque
from datetime import datetime
import random
import dash
from dash import Input, Output, dcc, html
import plotly.graph_objs as go

from modbus_client import read_u32, Reg

MAX_POINTS = 5000
INTERVAL_MS = 5000

registers = [
  Reg("Power IN", 30001),
  Reg("Power OUT", 30003)
]

addrs = [r.add for r in registers]

times = deque(maxlen=MAX_POINTS)
values = [deque(maxlen=MAX_POINTS) for _ in registers]

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H2("Energibalans"),
    dcc.Graph(id="live-sensor-graph"),
    dcc.Interval(
        id="interval-component",
        interval=INTERVAL_MS,
        n_intervals=0,
    ),
])


def update():
    # r = read_u32(addrs)
    # return r
    return [round(20.0 + random.uniform(-1.5, 1.5), 2) for _ in addrs]


@app.callback(
    Output("live-sensor-graph", "figure"),
    Input("interval-component", "n_intervals"),
)
def update_graph(n):
  times.append(datetime.now().strftime("%H:%M:%S"))
  r = update()
  for i in range(len(r)):
    values[i].append(r[i])

  fig = go.Figure(
      data=[
          go.Scatter(
              x=list(times),
              y=list(values[i]),
              mode="lines+markers",
              name=registers[i].name,
          ) for i in range(len(registers))
      ]
  )

  fig.update_layout(
      xaxis_title="Tid",
      yaxis_title="kW",
      margin=dict(l=40, r=20, t=20, b=40),
      uirevision="constant",
  )
  return fig


if __name__ == "__main__":
  app.run(debug=True)