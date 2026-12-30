def find_paper(papers,name):
    papers=[paper.casefold() for paper in papers]
    name=name.casefold()

    for paper in papers:
        if paper == name:
            return True
    else:
        return False

papers=["Anita","Bharat","Pravan","Harsh","lalit","Erick"]
names="Erick"
result=find_paper(papers,names)
if result:
    print("Name Found.")
else:
    print("Name not found.")