import { useState, useEffect } from "react";

const IMAGES = [
 
  "https://www.essentialchemicalindustry.org/images/stories/040_cracking/01-CrackingFig1Standort.jpg",
 "https://www.cem-int.com.au/wp-content/uploads/2022/04/chemical-plant-industry-header.jpg",
 
 ];

export default function HeroCarousel() {
  const [index, setIndex] = useState(0);

  useEffect(() => {
  if (IMAGES.length <= 1) return; // 🔥 KEY LINE

  const timer = setInterval(() => {
    setIndex((i) => (i + 1) % IMAGES.length);
  }, 4000);

  return () => clearInterval(timer);
}, []);

  if (!IMAGES[index]) return null; // 🔥 PREVENT EMPTY RENDER

  return (
    <div className="relative w-full max-w-full overflow-hidden rounded-xl">
      <img
        src={IMAGES[index]}
        alt="chemical plant"
        className="block w-full max-w-full object-cover
                   h-[160px] sm:h-[200px] md:h-[260px] lg:h-[300px]"
      />

      <div className="absolute inset-0 bg-black/40 flex items-center">
        <div className="px-4 md:px-10 text-white">
          <h1 className="text-lg sm:text-xl md:text-2xl font-bold">
            Chemical Equipment Visualizer
          </h1>
          <p className="text-xs sm:text-sm md:text-base opacity-90">
            Analyze • Compare • Optimize
          </p>
        </div>
      </div>
    </div>
  );
}