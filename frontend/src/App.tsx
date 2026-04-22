
import React, {useEffect, useState} from "react";
export default function App(){
 const [slots,setSlots]=useState<any[]>([]);
 useEffect(()=>{fetch("http://localhost:8000/slots").then(r=>r.json()).then(setSlots)},[]);
 return <div style={{padding:20,fontFamily:"Arial"}}>
   <h1>Premium Voice AI Agent</h1>
   <h3>Available Slots</h3>
   {slots.map((s,i)=><div key={i}>{s.doctor} - {s.time} - {s.free?"Available":"Booked"}</div>)}
 </div>
}
