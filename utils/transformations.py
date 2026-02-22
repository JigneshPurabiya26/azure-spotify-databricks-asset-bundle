class reusable:
    
    def drop_Cols(self,df,columns):
        
        df = df.drop(*columns)
        return df
