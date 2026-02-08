const getHardwareInfo = () => {
  const cpuThreads = navigator.hardwareConcurrency || "N/D";
  const memory = navigator.deviceMemory ? `${navigator.deviceMemory} GB` : "N/D";
  const os = navigator.userAgent.includes("Windows") ? "Windows (detectado)" : "Outro sistema";

  const canvas = document.createElement("canvas");
  const gl = canvas.getContext("webgl") || canvas.getContext("experimental-webgl");
  let gpu = "GPU não disponível";

  if (gl) {
    const debugInfo = gl.getExtension("WEBGL_debug_renderer_info");
    gpu = debugInfo
      ? gl.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL)
      : "GPU integrada (info limitada)";
  }

  return {
    cpu: `${cpuThreads} threads`,
    ram: memory,
    gpu,
    os,
  };
};

const updateHardwareUI = () => {
  const info = getHardwareInfo();
  document.getElementById("cpu").textContent = info.cpu;
  document.getElementById("ram").textContent = info.ram;
  document.getElementById("gpu").textContent = info.gpu;
  document.getElementById("os").textContent = info.os;
};

window.addEventListener("load", updateHardwareUI);
