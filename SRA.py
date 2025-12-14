def h2h_matrix(json_data):
    #Teams are the keys, wins and losses against opposing teams are values.
    #Would use sorted function but json data given already has teams sorted so wont use in this case.

    teams = json_data.keys()
    
    #Create empty string to hold team names
    header = ''
    #Loop through team names to create header and create equal spacing between team 
    #Use f string format specifier for consistent spacing
    for i in teams:
        header += f"{i:>6}"

    print(f'Tm: {header}')
    
    #Create line under header
    print('-' * (len(header) + 6))
    #Iterate through all the teams again for rows
    for team_row in teams:
        row = f"{team_row:<6}"
        #Iterate through all the teams again for the opponents in the columns
        for team_col in teams:
            #Team cannot play their own team so create a null value or a -- 
            if team_row == team_col:
                wins = "--"
            else:
                #Get values from the team versus their opponent
                record = json_data[team_row].get(team_col)
                #Grab wins because we read across wins and down for losses
                wins = record.get('W')
            row += f"{wins:<6}"
        print(row)


if __name__ == "__main__":
    json_data = {
'BRO': {

'BSN': { 'W': 10, 'L': 12 },

'CHC': { 'W': 15, 'L': 7 },

'CIN': { 'W': 15, 'L': 7 },

'NYG': { 'W': 14, 'L': 8 },

'PHI': { 'W': 14, 'L': 8 },

'PIT': { 'W': 15, 'L': 7 },

'STL': { 'W': 11, 'L': 11 }

},

'BSN': {

'BRO': { 'W': 12, 'L': 10 },

'CHC': { 'W': 13, 'L': 9 },

'CIN': { 'W': 13, 'L': 9 },

'NYG': { 'W': 13, 'L': 9 },

'PHI': { 'W': 14, 'L': 8 },

'PIT': { 'W': 12, 'L': 10 },

'STL': { 'W': 9, 'L': 13 }

},

'CHC': {

'BRO': { 'W': 7, 'L': 15 },

'BSN': { 'W': 9, 'L': 13 },

'CIN': { 'W': 12, 'L': 10 },

'NYG': { 'W': 7, 'L': 15 },

'PHI': { 'W': 16, 'L': 6 },

'PIT': { 'W': 8, 'L': 14 },

'STL': { 'W': 10, 'L': 12 }

},

'CIN': {

'BRO': { 'W': 7, 'L': 15 },

'BSN': { 'W': 9, 'L': 13 },

'CHC': { 'W': 10, 'L': 12 },

'NYG': { 'W': 13, 'L': 9 },

'PHI': { 'W': 13, 'L': 9 },

'PIT': { 'W': 13, 'L': 9 },

'STL': { 'W': 8, 'L': 14 }

},

'NYG': {

'BRO': { 'W': 8, 'L': 14 },

'BSN': { 'W': 9, 'L': 13 },

'CHC': { 'W': 15, 'L': 7 },

'CIN': { 'W': 9, 'L': 13 },

'PHI': { 'W': 12, 'L': 10 },

'PIT': { 'W': 15, 'L': 7 },

'STL': { 'W': 13, 'L': 9 }

},

'PHI': {

'BRO': { 'W': 8, 'L': 14 },

'BSN': { 'W': 8, 'L': 14 },

'CHC': { 'W': 6, 'L': 16 },

'CIN': { 'W': 9, 'L': 13 },

'NYG': { 'W': 10, 'L': 12 },

'PIT': { 'W': 13, 'L': 9 },

'STL': { 'W': 8, 'L': 14 }

},

'PIT': {

'BRO': { 'W': 7, 'L': 15 },

'BSN': { 'W': 10, 'L': 12 },

'CHC': { 'W': 14, 'L': 8 },

'CIN': { 'W': 9, 'L': 13 },

'NYG': { 'W': 7, 'L': 15 },

'PHI': { 'W': 9, 'L': 13 },

'STL': { 'W': 6, 'L': 16 }

},

'STL': {

'BRO': { 'W': 11, 'L': 11 },

'BSN': { 'W': 13, 'L': 9 },

'CHC': { 'W': 12, 'L': 10 },

'CIN': { 'W': 14, 'L': 8 },

'NYG': { 'W': 9, 'L': 13 },

'PHI': { 'W': 14, 'L': 8 },

'PIT': { 'W': 16, 'L': 6 }

}

}

h2h_matrix(json_data)