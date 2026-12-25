const poll = new Map();
function addOption(option){
    if(!option){
        return `Option cannot be empty`
    }
    else if(poll.get(option)){
        return `Option "${option}" already exists.`
    }else if(!poll.get(option)){
        poll.set(option);
        return `Option ${option} added to the poll.`

    }
}
console.log(addOption("j"))
console.log(poll)