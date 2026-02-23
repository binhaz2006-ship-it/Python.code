
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_excel('C:/Users/DELL/Downloads/61T2.xlsx',header=2)
df=df.sort_values(by='Điểm XT',ascending=False)
df['Xếp thứ tự'] = df['Điểm XT'].rank(ascending=False).astype(int)
print(df)
df.plot(kind='bar', x='HỌ VÀ TÊN', y='Điểm XT', figsize=(15, 8))
plt.title('Biểu đồ Điểm xét tuyển')
plt.xlabel('Tên sinh viên')
plt.ylabel('Điểm XT')
plt.show()