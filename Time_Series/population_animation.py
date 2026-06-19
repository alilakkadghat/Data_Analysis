import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation


df = pd.read_csv("Sales-Data-month-project\Time_Series\cleaned_data.csv")

def add_year_txt(ax,year):
    ax.text(0.9,0.1,str(year),transform=ax.transAxes,fontsize=12,alpha=0.8)

def create_animation(df):
    frames=df['Time'].unique()  
    fig,ax=plt.subplots(figsize=(12,6))
    def animate(frame):
        ax.clear()
        pop_frame=df[df["Time"]==frame]
        top_countries=pop_frame.nlargest(20,'TPopulation1Jan').sort_values('TPopulation1Jan',ascending=True)
        
        # Colors: bronze, silver, gold for top 3 after sorting ascending
        colors = ['skyblue'] * len(top_countries)

        colors[-1] = 'gold'      # 1st place
        colors[-2] = 'silver'    # 2nd place
        colors[-3] = '#CD7F32'   # Bronze

        ax.barh(top_countries['Location'],top_countries['TPopulation1Jan'],color=colors)
        add_year_txt(ax,frame)
        plt.tight_layout()

    anim=animation.FuncAnimation(fig,animate,frames=frames,interval=200)
    return anim

if __name__=='__main__':
    anim=create_animation(df)
    #anim.save('video.html',writer='html',fps=5)
    plt.show()