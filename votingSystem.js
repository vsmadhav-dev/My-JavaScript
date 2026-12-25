const poll = new Map();
function addOption(option){
    if(!option){
        return `Option cannot be empty.`
    }
    else if(poll.has(option)){
        return `Option "${option}" already exists.`
    }else if(!poll.has(option)){
        poll.set(option , new Set());
        return `Option "${option}" added to the poll.`

    }
}
function vote(option , voterId){
    const voter = poll.get(option)
    if(!voter){
        return `Option "${option}" does not exist.`
    }else {
        if(voter.has(voterId)){
            return `Voter ${voterId} has already voted for "${option}".`
        }else{
            voter.add(voterId);
            return `Voter ${voterId} voted for "${option}".`
        }
    }
}
function displayResults(){
    const lines = ["Poll Results:"]
    for(const [option , votes] of poll.entries()){
        lines.push(`${option}: ${votes.size} votes`)
    }
    return lines.join("\n")
}
addOption("kl");
addOption("l");
vote("kl" , 2)
vote("l" , 5)
console.log(addOption("j"))
console.log(vote("j" , 1))
console.log(poll)
console.log(displayResults())