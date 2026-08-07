def generate_insights(prediction):

    insights=[]

    if prediction<1500:

        insights.append("Low expected demand.")
        insights.append("Avoid keeping excessive inventory.")
        insights.append("Consider increasing promotions.")

    elif prediction<3000:

        insights.append("Moderate demand expected.")
        insights.append("Maintain regular stock.")
        insights.append("Current pricing looks reasonable.")

    else:

        insights.append("High demand expected.")
        insights.append("Increase inventory.")
        insights.append("Avoid stock shortages.")

    return insights