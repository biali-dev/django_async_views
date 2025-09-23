import asyncio
from django.http import HttpResponse

async def timer_view(request):
    """
    View assíncrona que conta de 1 até 5 segundos
    e só retorna a resposta depois do contador terminar.
    """
    output = []
    for i in range(1, 6):
        await asyncio.sleep(1)
        msg = f"⏱️ Segundo {i}"
        print(msg)
        output.append(msg)

    return HttpResponse("<br>".join(output))
