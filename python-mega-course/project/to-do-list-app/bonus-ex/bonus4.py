contents = ["All carrots are to be sliced longitudinally.", 
            "The carrots were reportedly sliced.",
            "The slicing process was well presented." ]

filenames = ["doc.txt", "report.txt", "presentation.txt"]

#zip->more or less works like enumerate
# a=[1,2,3]
# b=[10,20,30]

# x=zip(a,b)
# print(list(x))

# a="I am a string"\
  # "on my own"
for content, filename in zip(contents,filenames):
  file = open(f"python-mega-course/project/to-do-list-app/files/{filename}", 'w')
  # file = open(f"../files/{filename}", 'w')#.. means we go 1 directory up 
  file.write(content)

# countries = ["Albania", "Belgium", "Canada", "Denmark", "Ethiopia", "France"]
# for content, filename in zip(countries,countries):
#   file = open(f"python-mega-course/project/to-do-list-app/files/{filename}", 'w')
#   file.write(content)
#   file.close()