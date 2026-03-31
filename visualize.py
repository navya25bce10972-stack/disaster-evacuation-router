import folium
import webbrowser

def visualize(graph, astar_path, danger_zones, start, epicenter, shelter):
    epi_coords = (graph.nodes[epicenter]['y'], graph.nodes[epicenter]['x'])
    m = folium.Map(location=epi_coords, zoom_start=13)

    ripple_html = """
    <style>
    @keyframes ripple {
        0% { transform: scale(0.1); opacity: 0.8; }
        100% { transform: scale(4); opacity: 0; }
    }
    .ripple-container { position: relative; width: 0; height: 0; }
    .ripple {
        position: absolute;
        width: 100px; height: 100px;
        border-radius: 50%;
        background: rgba(255, 0, 0, 0.4);
        top: -50px; left: -50px;
        animation: ripple 3s ease-out infinite;
    }
    .ripple:nth-child(2) { animation-delay: 0.75s; }
    .ripple:nth-child(3) { animation-delay: 1.5s; }
    .ripple:nth-child(4) { animation-delay: 2.25s; }
    </style>
    """
    folium.Element(ripple_html).add_to(m.get_root().header)

    ripple_icon = folium.DivIcon(
        html="""
            <div class='ripple-container'>
                <div class='ripple'></div>
                <div class='ripple'></div>
                <div class='ripple'></div>
                <div class='ripple'></div>
            </div>
        """,
        icon_size=(0, 0),
        icon_anchor=(0, 0)
    )
    folium.Marker(location=epi_coords, icon=ripple_icon).add_to(m)
    folium.Marker(location=epi_coords, tooltip='Disaster Epicenter',
                  icon=folium.Icon(color='red', icon='fire', prefix='fa')).add_to(m)

    start_coords = (graph.nodes[start]['y'], graph.nodes[start]['x'])
    folium.Marker(location=start_coords, tooltip='Evacuation Start',
                  icon=folium.Icon(color='blue', icon='user', prefix='fa')).add_to(m)

    shelter_coords = (graph.nodes[shelter]['y'], graph.nodes[shelter]['x'])
    folium.Marker(location=shelter_coords, tooltip='Safe Shelter',
                  icon=folium.Icon(color='green', icon='home', prefix='fa')).add_to(m)

    route_coords = [(graph.nodes[n]['y'], graph.nodes[n]['x']) for n in astar_path]
    folium.PolyLine(route_coords, color='blue', weight=5, opacity=0.8,
                    tooltip='Evacuation Route').add_to(m)

    m.save('evacuation_map.html')
    print("Map saved! Open evacuation_map.html in your browser!")
    webbrowser.open('http://127.0.0.1:5500/evacuation_map.html')


def show_selection_map(graph, epicenter, shelter, city_name, disaster):
    epi_coords = (graph.nodes[epicenter]['y'], graph.nodes[epicenter]['x'])
    shel_coords = (graph.nodes[shelter]['y'], graph.nodes[shelter]['x'])

    m = folium.Map(location=epi_coords, zoom_start=13)

    click_script = """
    <script>
    document.addEventListener("DOMContentLoaded", function() {
        setTimeout(function() {
            var maps = Object.keys(window).filter(k => k.startsWith('map_'));
            if (maps.length > 0) {
                window[maps[0]].on('click', function(e) {
                    var coords = e.latlng.lat.toFixed(7) + ", " + e.latlng.lng.toFixed(7);
                    L.popup()
                        .setLatLng(e.latlng)
                        .setContent("<b>📍 Your coordinates:</b><br><b>" + coords + "</b><br><br><i>Copy and paste into terminal</i>")
                        .openOn(window[maps[0]]);
                });
            }
        }, 500);
    });
    </script>
    """
    m.get_root().html.add_child(folium.Element(click_script))

    folium.Marker(location=epi_coords, tooltip='Disaster Epicenter',
                  icon=folium.Icon(color='red', icon='fire', prefix='fa')).add_to(m)
    folium.Marker(location=shel_coords, tooltip='Safe Shelter',
                  icon=folium.Icon(color='green', icon='home', prefix='fa')).add_to(m)

    instructions_html = f"""
    <div style="
        position: fixed;
        top: 10px; right: 10px;
        z-index: 1000;
        background: white;
        padding: 15px;
        border-radius: 8px;
        border: 2px solid #333;
        font-family: Arial;
        max-width: 280px;
        box-shadow: 2px 2px 6px rgba(0,0,0,0.3);">
        <b>🚨 {city_name} — {disaster}</b><br><br>
        <b>🔴 Red marker</b> = Disaster Epicenter<br>
        <b>🟢 Green marker</b> = Safe Shelter<br><br>
        <hr>
        <b>📍 To get your location:</b><br>
        1. Click anywhere on the map<br>
        2. A popup shows your coordinates<br>
        3. Copy the coordinates<br>
        4. Go back to terminal and paste<br><br>
        <i>Format: lat, lon (e.g. 23.25, 77.40)</i>
    </div>
    """
    m.get_root().html.add_child(folium.Element(instructions_html))

    m.save('selection_map.html')
    print("\nOpening city map in browser...")
    webbrowser.open('http://127.0.0.1:5500/selection_map.html')