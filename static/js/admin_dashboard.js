// Count Animation

const counters = document.querySelectorAll(".count");

counters.forEach(counter => {

    counter.innerText = "0";

    const updateCounter = () => {

        const target = +counter.getAttribute("data-target");
        const count = +counter.innerText;

        const increment = target / 100;

        if (count < target) {

            counter.innerText = `${Math.ceil(count + increment)}`;

            setTimeout(updateCounter, 20);

        } else {

            counter.innerText = target;

        }

    };

    updateCounter();

});


// ======================
// Bar Chart
// ======================

const barCtx = document.getElementById("barChart").getContext("2d");

new Chart(barCtx,{

    type:"bar",

    data:{

        labels:[
            "Users",
            "Reports",
            "Doctors",
            "History",
            "Downloads"
        ],

        datasets:[{

            label:"HealSmart Data",

            data:[
                250,
                180,
                35,
                400,
                120
            ],

            backgroundColor:[
                "#8b5cf6",
                "#ec4899",
                "#3b82f6",
                "#f59e0b",
                "#10b981"
            ],

            borderRadius:10

        }]

    },

    options:{

        responsive:true,

        plugins:{

            legend:{
                display:false
            }

        }

    }

});


// ======================
// Pie Chart
// ======================

const pieCtx=document.getElementById("pieChart").getContext("2d");

new Chart(pieCtx,{

    type:"pie",

    data:{

        labels:[
            "Recovered",
            "Under Treatment",
            "Critical"
        ],

        datasets:[{

            data:[
                65,
                25,
                10
            ],

            backgroundColor:[
                "#10b981",
                "#f59e0b",
                "#ef4444"
            ]

        }]

    },

    options:{

        responsive:true

    }

});