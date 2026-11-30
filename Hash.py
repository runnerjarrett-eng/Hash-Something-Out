#This version of the hash function uses ASCII values of the charcters in the titles and quotes and multiples the value by ten more than the previous value for each character in the quote or title and then adds that value to the total to determine the hash value. Then it adds the movies to a linked list at a possition dependant on the hash hash value.
import time
#defines movie
def createMovie(movie_title,genre,release_date,director,box_office_revenue,rating,duration_minutes,production_company,quote):
    movie = {
        "movie_title":movie_title,
        "genre":genre,
        "release_date":release_date,
        "director":director,
        "box_office_revenue":box_office_revenue,
        "rating":rating,
        "duration_minutes":duration_minutes,
        "production_company":production_company,
        "quote":quote,
    }
    return movie
#this function finds a hash value for each input by adding the ASCII values together of each chacter in the string after multiplying each new ASCII value by ten more than the previous value.
def hashFunc(value, size):
    out=0
    this=1
    for char in value:
        out+=ord(char)*this
        this*=10
    #print(out%size)
    return out % size

#this function adds movies to the linked list based on the hash value of either the title or the quote depending on which one is used as the key.
def add(this_list, data, key, size):
    index=hashFunc(data[key],size)
    if this_list[index]==[None]:
        this_list[index]=[data]
    else:
        this_list[index].append(data)

#I added a find function so that it is possible to check if a movie is stored in a list and where.
def find(this_list, data, key, size):
    index=hashFunc(data,size) 
    if (len(this_list[index])==1):
        if (this_list[index][0][key]==data):
            print (f"{data} is in the list at {index}")
        else:
            print(f"{data} is not in the list")
    elif (len(this_list[index])>1):
        inHere=0
        for i in this_list[index]:
            if i[key] == data:
                print (f"{data} is in the list at {index}")
                inHere=1
        if inHere==0:
            print(f"{data} is not in the list")
    else:
            print(f"{data} is not in the list")
                

    
#main function
def main():
    with open('MOCK_DATA.csv', 'r') as mData:
        lines = mData.readlines()
        size=len(lines)
        title_as_key = [[None]]*size
        quote_as_key = [[None]]*size

        #title hash table
        start = time.time()
        for n in range(len(lines)):
            if n>0:
                if lines[n][0]!='"':
                    split=lines[n].split(',')
                else:
                    #deals with when a quote is used for the movie title 
                    split=[None]*9
                    check=-1
                    num2=0
                    temp=''
                    for char in lines[n]:
                        if char =='"' and check < 1:
                            temp+=char
                            check+=1
                        elif check >= 1 and char==',' or char == lines[n][len(lines[n])-1]:
                            
                            split[num2]= temp
                            num2+=1
                            temp=''
                        else:
                            temp+=char
                movieToAdd = createMovie(split[0],split[1],split[2],split[3],split[4],split[5],split[6],split[7],split[8])
                key="movie_title"
                add(title_as_key, movieToAdd, key,size)
        end = time.time()
        title_time = end-start
        
        #quote hash table
        start = time.time()
        for n in range(len(lines)):
            if n>0:
                if lines[n][0]!='"':
                    split=lines[n].split(',')
                else:
                    #deals with when a quote is used for the movie title 
                    split=[None]*9
                    check=-1
                    num2=0
                    temp=''
                    for char in lines[n]:
                        if char =='"' and check < 1:
                            temp+=char
                            check+=1
                        elif check >= 1 and char==',' or char == lines[n][len(lines[n])-1]:
                            
                            split[num2]= temp
                            num2+=1
                            temp=''
                        else:
                            temp+=char
                        
                        

                #print(split[0])
                movieToAdd = createMovie(split[0],split[1],split[2],split[3],split[4],split[5],split[6],split[7],split[8])
                key="quote"
                add(quote_as_key, movieToAdd, key,size)
        end = time.time()
        quote_time = end-start

        title_collisions=0
        title_unused_space=0
        #finds collisions and unsed spaces for the title hash table
        for movie in title_as_key:
            if len(movie) > 1:
                title_collisions+=len(movie)
            elif movie == [None]:
                title_unused_space+=1
        

        quote_collisions=0
        quote_unused_space=0
        #finds collisions and unsed spaces for the quote hash table
        for movie in quote_as_key:
            if len(movie) >1:
                quote_collisions+=len(movie)
            elif movie == [None]:
                quote_unused_space+=1
        
        #prints the results
        print(f"title_collisions: {title_collisions}")
        print(f"quote_collisions: {quote_collisions}")
        print(f"quote_unused_space: {quote_unused_space}")
        print(f"title_unused_space: {title_unused_space}")
        print(f"title_time: {title_time}")
        print(f"quote_time: {quote_time}")

main()




