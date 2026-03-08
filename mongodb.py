import traceback
import pymongo

uri = "mongodb+srv://omuteche:Eddie%40basil72@cluster0.ghxyzhp.mongodb.net/amazingoutfits?appName=Cluster0"
client = pymongo.MongoClient(uri, tls=True, tlsAllowInvalidCertificates=True)
result = str(client)

if "connect=True" in result:
    try:
        print("MONGODB CONNECTED SUCCESSFULLY ✅")
    except:
        pass
else:
    try:
        print("MONGODB CONNECTION FAILED ❌")
    except:
        pass

folder = client["MASTER_DATABASE"] 
usersdb = folder.USERSDB 
chats_auth = folder.CHATS_AUTH 
gcdb = folder.GCDB 
sksdb = client["SKS_DATABASE"].SKS 
confdb = client["SKS_DATABASE"].CONF_DATABASE
