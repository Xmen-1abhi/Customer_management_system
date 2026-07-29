import pandas as pd
import plotly.express as px
import streamlit as st
import mysql.connector
st.logo("https://static.vecteezy.com/system/resources/previews/007/198/412/non_2x/cms-letter-logo-design-on-white-background-cms-creative-initials-letter-logo-concept-cms-letter-design-vector.jpg",size="large")
st.set_page_config(page_title="Customer Managemnt System",page_icon="https://cdn-icons-png.flaticon.com/512/2867/2867263.png")
st.title(":red[CUSTOMER MANGEMENT SYSTEM]",text_alignment="center")
tab1,tab2,tab3,tab4=st.tabs(["HOME","LOGIN PAGE","ACCOUNTS","SALES PIPELINE"])
with tab1:
    st.header("About")
    c=st.container(border=True)
    c.write("CMS stands for customer  management system , which is a system for managing all of your company’s interactions with current and potential customers.")
    st.image("https://miro.medium.com/v2/resize:fit:1400/1*KpodfCbSQhuPN5HTambcOg.gif")
with tab2:
     if 'login' not in st.session_state:
        st.session_state['login']=False
     ud=st.text_input("Enter User ID")
     un=st.text_input("Enter User Password")
     btn=st.button("Login")
     if btn:
        mydb=mysql.connector.connect(host="localhost",user="root",password="abhi12345678",database="cms")
        c=mydb.cursor()
        c.execute("select*from user_detail")
        for r in c:
            if(r[0]==ud and r[1]==un):
                st.session_state['login']=True
                break
        if(not st.session_state['login']):
            st.write("Incorrect ID or Password")
     if(st.session_state['login']):
         st.write("Login successful")
         choice=st.selectbox("Feature",("Add Sales Agent","Products Details"))
         if(choice=="Add Sales Agent"):
             l,r=st.columns(2)
             l.space("small")
             a= l.text_input("Enter Sales Agent")
             r.space("small")
             b=r.text_input("Enter Regional Office")
             btn=st.button("Add")
             if btn:
                 temp=pd.DataFrame({"sales_agent":[a],"regional_office":[b]})
                 csv_file="sales_teams.csv"
                 try:
                     df = pd.read_csv(csv_file)
                     df = pd.concat([df, temp])
                     df.to_csv(csv_file, index=False)
                 except FileNotFoundError:
                     temp.to_csv(csv_file, index=False)
                 st.success("Data added successfully")
         if(choice=="Products Details"):
             df=pd.read_csv("products.csv")
             st.dataframe(df)
with tab3:
    st.header("Know about Company Revenue and Company Employees Details")
    choice=st.selectbox("OPTIONS",("Revenue","Employees"))
    if(choice=="Revenue"):
        df=pd.read_csv("accounts.csv")
        fig=px.bar(x=df["account"],y=df["revenue"])
        st.plotly_chart(fig)
    elif(choice=="Employees"):
        df=pd.read_csv("accounts.csv")
        fig=px.bar(x=df["account"],y=df["employees"])
        st.plotly_chart(fig)
with tab4:
    st.header("Sales Pipline")
    c=st.container(border=True)
    c.write("A sales pipeline in CMS is a visual representation of the stages a prospect moves through, from initial contact to closing a deal, allowing sales teams to track progress, forecast revenue, and manage actions")
    choice=st.selectbox("Options",("Sales Chart","Adding Sales Value"))
    if(choice=="Sales Chart"):
        df=pd.read_csv("sales_pipeline.csv")
        st.dataframe(df)
    elif(choice=="Adding Sales Value"):
        ui=st.text_input("Enter Opportunity ID")
        sa=st.text_input("Enter Sales Agent")
        pr=st.text_input("Enter the Product ")
        ac=st.text_input("Enter account")
        ds=st.text_input("Enter Deal stage")
        ed=st.text_input("Enter Engage date")
        cd=st.text_input("Enter Close date")
        cv=st.text_input("Enter close value")
        btn1=st.button("Add")
        if btn1:
            temp1=pd.DataFrame({"opportunity_id":[ui],"sales_agent":[sa],"product":[pr],"account":[ac],"deal_stage":[ds],"engage_stage":[ed],"close_date":[cd],"close_value":[cv]})
            csv_file="sales_pipeline"
            try:
                df = pd.read_csv(csv_file)
                df = pd.concat([df, temp1])
                df.to_csv(csv_file, index=False)
            except FileNotFoundError:
                temp.to_csv(csv_file, index=False)
            st.success("Data added successfully")
       
    


