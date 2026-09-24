from itertools import count
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from fontTools.misc.cython import returns
from fontTools.voltLib import error
from hypothesis.extra.pandas import column
from pandas.conftest import dropna
from plotly.graph_objs.scattermapbox.marker.colorbar import title
from requests import options
from streamlit import sidebar


@st.cache_data
def load_data():
 df=pd.read_csv("C:\\Users\\Diksha Thakur\\Downloads\\Merged_IPL_Data.csv")
 return df
df =load_data()
st.image("C:\\Users\\Diksha Thakur\\Downloads\\IPL image.webp",width=500)
st.set_page_config(page_title= "IPL Dashboard",layout="wide")
#st.image("C:\\Users\\Diksha Thakur\\Downloads\\IPL image.webp",width=500)
st.title("IPL Data Analysis Dashboard")
st.write("IPL Data Dashboard")
st.subheader("🏏Match Details 👀")
st.sidebar.header("IPL Dashboard Filter")

#using Sidebar Filter: Sorted : tolist
# First select Match No
match_no_filter = st.sidebar.selectbox("Select Match No"
    ,options=["all"] + sorted(df["match_no"].dropna().unique().tolist()))
# Team options depend on selected match
if match_no_filter == "all":
    team_options = sorted(pd.concat([df["team1"], df["team2"]]).dropna().unique().tolist())
else:
    match_df = df[df["match_no"] == match_no_filter]
    team_options = sorted(  pd.concat([match_df["team1"], match_df["team2"]]).dropna().unique().tolist() )

# Now select Team
team_filter = st.sidebar.selectbox("Select Team",
            options=["all"] + team_options)
winner_filter=st.sidebar.selectbox("Winner",
            options=["all"]+sorted(df["winner"].dropna().unique().tolist()))
venue_filter=st.sidebar.selectbox("venue",
            options=["all"]+sorted(df["venue"].dropna().unique().tolist()))
batsman_filter=st.sidebar.selectbox("batsman",
            options=["all"]+sorted(df["batsman"].dropna().unique().tolist()))
bowler_filter=st.sidebar.selectbox("bowler",
            options=["all"]+sorted(df["bowler"].dropna().unique().tolist()))



#Apply Filter:
fil_df=df.copy()
# Filter by Match No
if match_no_filter != "all":
    fil_df = fil_df[fil_df["match_no"] == match_no_filter]
# Filter by Team (team1 or team2)
if team_filter != "all":
    fil_df = fil_df[
        (fil_df["team1"] == team_filter) |  (fil_df["team2"] == team_filter) ]

if winner_filter !="all":
 fil_df=fil_df[fil_df["winner"]==winner_filter]
if venue_filter !="all":
    fil_df=fil_df[fil_df["venue"]==venue_filter]
if batsman_filter != "all":
    fil_df=fil_df[fil_df["batsman"]==batsman_filter]
if bowler_filter != "all":
    fil_df=fil_df[fil_df["bowler"]==bowler_filter]
#KPIs:show important statistics

st.subheader("Dashboard KPIs")
col1,col2,col3,col4=st.columns(4)

col1.metric("Total Match",fil_df["match_no"].nunique())
col2.metric(" Total Wicket",fil_df["is_wicket"].sum())
col3.metric("Total Runs",fil_df["total_run"].sum())
col4.metric("Total Balls",fil_df["ball"].sum())

st.write(fil_df)
st.subheader("filter Data")
st.dataframe(fil_df)

#using a groupby()avg top batsman:(bar function is used to create a bar chart)

st.subheader("Top 10 Batsman")
top_batsman=(fil_df.groupby("batsman")["batsman_run"]
        .sum().sort_values(ascending=False).head(10).reset_index())
fig1=px.bar(top_batsman,x="batsman",y="batsman_run",
title=" Top 10 Batsman by runs")
st.plotly_chart(fig1,use_container_width=True)

# # bar chart
# st.subheader(" Top 10 Bowler")
# Top_Bowler=(fil_df.groupby("bowler")["is_wicket"]
#             .sum().sort_values (ascending=False).head(10).reset_index())
# fig2=px.bar(Top_Bowler,x="bowler",y="is_wicket",
# title=" Top 10 bowler by is_wicket")
# st.plotly_chart(fig2,use_container_width=True)


# Bowler wicket analysis
st.subheader("Bowler Wicket ")

# Count wickets taken by each bowler
bowler_wickets = (
    fil_df.groupby("bowler")["is_wicket"]
    .sum()
    .reset_index()
)

# Rename columns for clarity
bowler_wickets.columns = ["Bowler", "Wickets"]

# Sort bowlers by wickets
bowler_wickets = bowler_wickets.sort_values(
    by="Wickets",
    ascending=False
)

# Create bar chart
fig = px.bar(
    bowler_wickets,
    x="Bowler",
    y="Wickets",
    text="Wickets",
    title="Bowler Wickets (Including 0 Wickets)"
)

# Rotate bowler names for better visibility
fig.update_layout(
    xaxis_tickangle=-45,
    xaxis_title="Bowler Name",
    yaxis_title="Number of Wickets"
)

st.plotly_chart(fig, use_container_width=True)

#pie chart (percentage distribution)

st.subheader("Match Winner")
winner_df=fil_df ["winner"].value_counts().reset_index()
winner_df.columns=["winner","count"]
fig3=px.pie(winner_df,names="winner",values= "count")
title="Match Winner"
st.plotly_chart(fig3,use_container_width=True)

