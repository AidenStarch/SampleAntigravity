import pandas as pd
import plotly.express as px

def main():
    print("Hello from sampleantigravity!")
    
    df = pd.read_csv("/Users/aidenstarcher/SampleAntigravity/Tornados-US-2011-2022.csv")
    
    df_year = df.groupby('yr')['om'].nunique().reset_index()
    
    print(df_year)
    
    fig = px.bar(df_year, x='yr', y='om')
    fig.show()

    #AI Section

        # If you want to see a plot, you'll need to add a plotly call here
    fig = px.bar(df_year, x='yr', y='om', title='Tornadoes per Year')
    fig.show()

    # Determine Top 10 most dangerous states by total casualties (fatalities + injuries)
    df['casualties'] = df['inj'] + df['fat']
    dangerous_states = df.groupby('st')['casualties'].sum().reset_index()
    top_10_states = dangerous_states.sort_values(by='casualties', ascending=False).head(10)

    # Create the visualization
    fig2 = px.bar(top_10_states, 
                  x='st', 
                  y='casualties', 
                  title='Top 10 States with the Most Dangerous Tornadoes (Total Casualties)',
                  labels={'st': 'State', 'casualties': 'Total Casualties (Injuries + Fatalities)'},
                  color='casualties',
                  color_continuous_scale='Reds')
    fig2.show()
    

if __name__ == "__main__":
    main()



