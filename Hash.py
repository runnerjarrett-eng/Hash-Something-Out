#This version of the hash function uses ASCII values of the charcters in the titles and quotes and adds that value to the total to determine the hash value. Then it adds the movies to a linked list at a possition dependant on the hash hash value or if that space is filled it fiinds the next availble free space.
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
#this function finds a hash value for each input by adding the ASCII values together of each chacter in the string.
def hashFunc(value, size):
    out=0
    for char in value:
        out+=ord(char)
    return out % size

#this function adds movies to the linked list based on the hash value of either the title or the quote depending on which one is used as the key. or if that space is filled it finds the next availible spot in the hash function.
def add(this_list, data, key, size):
    index=hashFunc(data[key],size)
    if this_list[index]==[None]:
        this_list[index]=[data]
    else:
        while this_list[index]!=[None]:
            if index == len(this_list)-1:
                index=0
            else:
                index+=1
        this_list[index]=[data]
        

#I added a find function so that it is possible to check if a movie is stored in a list and where. also updated so that it still works with the new linear probing method.
def find(this_list, data, key, size):
    index=hashFunc(data,size) 
    if this_list[index]==[None]:
        print(f"{data} is not in the list")
    else:
        num1=0
        while this_list[index][0][key]!=data:
            num1+=1
            if index == len(this_list)-1:
                index=0
            else:
                index+=1
            if num1>len(this_list):
                print(f"{data} is not in the list")
                return
        print (f"{data} is in the list at {index}")

                

    
#main function
def main():
    with open('MOCK_DATA.csv', 'r') as mData:
        lines = mData.readlines()
        size=len(lines)-1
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




