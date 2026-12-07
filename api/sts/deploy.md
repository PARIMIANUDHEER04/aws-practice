
aws iam create-user --user-name sts-machine-user

aws iam create-access-key --user-name sts-machine-user --output table

aws configure

aws sts assume-role --role-arn arn:aws:iam::500544879420:role/newStack-StsRole-5HOQDNLfTSR2 --role-session new-session


"AccessKeyId": "ASIAX",
"SecretAccessKey": "yROmqbo8LX+Tdx",
"SessionToken": "IQoJb3JpZ2luX2VjEBoaCmFwLXNvdXRoLTEiRjBEAiBTFnQ5CSNtI/BrTVNgBv8mX6SkzvkwA4KMfg9JIqIBEQIgG1zdqd9zkeLiluyvsVB+OMHwydu32LE9s64OHEMeWHMqoQII4///////////",

aws iam delete-access-key --access-key-id AKIAXJ --user-name sts-machine-user

aws iam delete-user --user-name sts-machine-user