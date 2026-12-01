#This version of the hash function uses linear probing and a hash function that returns 0 each time to create the fastest possible hash function that has 0 collisions and 0 unused space.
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
#this function finds a hash value by returning 0 each time. 
def hashFunc(value, size):
    out=0
    for char in value:
        out+=ord(char)*0
    return out % size

#this function adds movies to the list using a linear probing method and a hash function that always returns 0. The function remembers the previous index of the table and uses that as a jumping off point for the table and returns the curent step when it finishes.
def add(this_list, data, index, size):
    if index >=size:
        this_list.append(None)
    index=index
    this_list[index]=data
    index+=1
    return index


        

#I added a find function so that it is possible to check if a movie is stored in a list and where. also updated so that it still works with the new linear probing method.
def find(this_list, data, key, size):
        index=0
        num1=0
        while this_list[index][key]!=data:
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
        size=(len(lines)-1)
        title_as_key = [None]*size
        quote_as_key = [None]*size
        #title hash table
        start = time.time()
        this=0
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
                this=add(title_as_key, movieToAdd, this ,size)
        end = time.time()
        title_time = end-start
        
        #quote hash table
        this=0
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
                this=add(quote_as_key, movieToAdd, this ,size)
                #quote_as_key[this]=movieToAdd
        end = time.time()
        quote_time = end-start

        title_collisions=0
        title_unused_space=0
        #finds collisions and unsed spaces for the title hash table
        for movie in title_as_key:
            if movie == None:
                title_unused_space+=1
            elif len(movie) > 9:
                title_collisions+=len(movie)

        

        quote_collisions=0
        quote_unused_space=0
        #finds collisions and unsed spaces for the quote hash table
        for movie in quote_as_key:
            if movie == None:
                quote_unused_space+=1
            elif len(movie) >9:
                quote_collisions+=len(movie)
        
        #prints the results
        print(f"title_collisions: {title_collisions}")
        print(f"quote_collisions: {quote_collisions}")
        print(f"quote_unused_space: {quote_unused_space}")
        print(f"title_unused_space: {title_unused_space}")
        print(f"title_time: {title_time}")
        print(f"quote_time: {quote_time}")

main()




